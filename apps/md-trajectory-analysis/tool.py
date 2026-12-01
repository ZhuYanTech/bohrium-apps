import csv
import json
from pathlib import Path

import MDAnalysis as mda
import numpy as np

TOPOLOGY_FORMATS = {".ent": "PDB", ".parm7": "PARM7"}
TRAJECTORY_FORMATS = {".mdcrd": "TRJ", ".ncdf": "NCDF"}
MAX_TRAJECTORY_BYTES = 500 * 1024 * 1024
MAX_TOPOLOGY_BYTES = 50 * 1024 * 1024


def coordinates(atoms):
    xyz = atoms.positions.astype(np.float64)
    if not np.isfinite(xyz).all():
        raise ValueError("轨迹包含非有限坐标。")
    return xyz


def fitted(xyz, target):
    centered = xyz - xyz.mean(axis=0)
    target_center = target.mean(axis=0)
    u, _, vt = np.linalg.svd(centered.T @ (target - target_center))
    handedness = np.linalg.det(u @ vt)
    u[:, -1] *= 1 if handedness >= 0 else -1
    return centered @ u @ vt + target_center


def reference_coordinates(universe, atoms, options):
    if options.reference == "last":
        universe.trajectory[-1]
        return coordinates(atoms)
    universe.trajectory[0]
    first = coordinates(atoms)
    if options.reference == "first":
        return first
    mean = np.zeros_like(first)
    for count, _ in enumerate(universe.trajectory[::options.step], 1):
        xyz = coordinates(atoms)
        if options.align:
            xyz = fitted(xyz, first)
        mean += (xyz - mean) / count
    return mean


def analyze(options, topology: Path, trajectory: Path, output: Path) -> None:
    if not (options.rmsd or options.rmsf or options.rg):
        raise ValueError("请至少选择一项分析。")
    if topology.stat().st_size > MAX_TOPOLOGY_BYTES or trajectory.stat().st_size > MAX_TRAJECTORY_BYTES:
        raise ValueError("拓扑文件上限 50 MiB，轨迹文件上限 500 MiB。")
    universe = mda.Universe(
        str(topology), str(trajectory),
        topology_format=TOPOLOGY_FORMATS.get(topology.suffix.lower()),
        format=TRAJECTORY_FORMATS.get(trajectory.suffix.lower()),
    )
    atoms = universe.select_atoms(options.selection)
    if not len(atoms):
        raise ValueError("原子选择未匹配任何原子。")
    if options.align and (options.rmsd or options.rmsf) and len(atoms) < 3:
        raise ValueError("拟合至少需要三个选中原子。")
    if not len(universe.trajectory):
        raise ValueError("轨迹中没有可读取的帧。")
    target = reference_coordinates(universe, atoms, options) if options.rmsd or options.rmsf else None
    masses = atoms.masses if options.rg else None
    if masses is not None and (not np.isfinite(masses).all() or np.any(masses <= 0)):
        raise ValueError("回转半径需要选区各原子具备有效的正质量；可补充拓扑质量或关闭该项。")

    output.mkdir(parents=True, exist_ok=True)
    mean = np.zeros((len(atoms), 3))
    sum_squared = np.zeros(len(atoms))
    columns = ["frame", "time_ps"]
    if options.rmsd:
        columns.append("rmsd_angstrom")
    if options.rg:
        columns.append("radius_of_gyration_angstrom")
    count = 0
    with (output / "frames.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(columns)
        for count, timestep in enumerate(universe.trajectory[::options.step], 1):
            xyz = coordinates(atoms)
            if options.align and target is not None:
                xyz = fitted(xyz, target)
            row = [timestep.frame, f"{timestep.time:.8g}"]
            if options.rmsd:
                rmsd = np.sqrt(np.mean(np.sum((xyz - target) ** 2, axis=1)))
                row.append(f"{rmsd:.8g}")
            if options.rg:
                center = np.average(xyz, axis=0, weights=masses)
                rg = np.sqrt(np.average(np.sum((xyz - center) ** 2, axis=1), weights=masses))
                row.append(f"{rg:.8g}")
            if options.rmsf:
                delta = xyz - mean
                mean += delta / count
                sum_squared += np.sum(delta * (xyz - mean), axis=1)
            writer.writerow(row)
    if options.rmsf:
        fluctuation = np.sqrt(np.maximum(sum_squared / count, 0))
        with (output / "rmsf.csv").open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["atom_index", "segment", "residue_id", "residue", "atom", "rmsf_angstrom"])
            for atom, value in zip(atoms, fluctuation):
                writer.writerow([atom.index, atom.segid, atom.resid, atom.resname, atom.name, f"{value:.8g}"])
    summary = {
        "frames_processed": count,
        "atom_count": len(atoms),
        "atom_selection": options.selection,
        "aligned": options.align and target is not None,
        "reference": options.reference if target is not None else None,
        "step": options.step,
        "analyses": {"rmsd": options.rmsd, "rmsf": options.rmsf, "rg": options.rg},
        "time_unit": "ps",
        "length_unit": "angstrom",
    }
    (output / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
