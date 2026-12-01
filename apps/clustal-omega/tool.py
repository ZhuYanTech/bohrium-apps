import gzip
import os
import re
import shlex
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

MAX_INPUT_BYTES = 50 * 1024 * 1024
FORMATS = {
    "fasta": ("fa", "fasta"),
    "clustal": ("clu", "aln"),
    "phylip": ("phy", "phy"),
    "msf": ("msf", "msf"),
    "stockholm": ("st", "sto"),
    "selex": ("selex", "selex"),
    "vienna": ("vie", "vie"),
}
MODES = {
    "sequences": {"sequences"},
    "profiles": {"profile_one", "profile_two"},
    "add-to-profile": {"sequences", "profile_one"},
}
INPUT_OPTIONS = {
    "sequences": "--infile",
    "profile_one": "--profile1",
    "profile_two": "--profile2",
}


def read_upload(file_path):
    path = Path(file_path.get_full_path())
    reader = gzip.open if path.suffix.lower() == ".gz" else open
    with reader(path, "rb") as handle:
        data = handle.read(MAX_INPUT_BYTES + 1)
    if len(data) > MAX_INPUT_BYTES:
        raise ValueError(f"{path.name} exceeds the 50 MiB input limit")
    return data


def normalize_fasta(text, allow_shorthand):
    lines = [line for line in text.splitlines() if line.strip() and not line.startswith("#")]
    for line_number, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith(">") and not line.startswith(">"):
            raise ValueError(f"FASTA header on line {line_number} must start with >")
    if allow_shorthand and lines and all(re.fullmatch(r">\S+\s+[A-Za-z.*-]+", line) for line in lines):
        lines = ["\n".join(line.split(maxsplit=1)) for line in lines]
    return "\n".join(lines) + "\n"


def write_inputs(options, directory):
    paths = {}
    for slot, flag in INPUT_OPTIONS.items():
        data = getattr(options, slot).strip("\r\n")
        upload_field = "sequence_file" if slot == "sequences" else f"{slot}_file"
        upload = getattr(options, upload_field)
        if data.strip() and upload:
            raise ValueError(f"Use either pasted text or a file for {slot}")
        required = slot in MODES[options.mode]
        if required != bool(data.strip() or upload):
            raise ValueError(f"{slot} is {'required' if required else 'not used'} in {options.mode} mode")
        if not required:
            continue
        if upload:
            data = read_upload(upload).decode("utf-8-sig")
        elif len(data.encode("utf-8")) > MAX_INPUT_BYTES:
            raise ValueError(f"{slot} exceeds the 50 MiB input limit")
        if not data.strip():
            raise ValueError(f"{slot} is empty")
        if slot == "sequences" and data.startswith("@") and options.native_input_format == "auto":
            raise ValueError("FASTQ is not an alignment input. Convert to FASTA first.")
        first = next((line for line in data.splitlines() if line.strip() and not line.startswith("#")), "")
        if first.lstrip().startswith(">"):
            data = normalize_fasta(data, allow_shorthand=slot == "sequences")
            sequence_count = sum(line.startswith(">") for line in data.splitlines())
            if slot == "sequences" and options.mode == "sequences":
                minimum = 3 if options.output_distances or options.output_tree or options.percent_identity else 2
                if sequence_count < minimum:
                    raise ValueError(f"This run requires at least {minimum} input sequences")
        path = directory / f"{slot}.txt"
        path.write_text(data, encoding="utf-8")
        paths[flag] = path
    return paths


def configure(options, directory, output):
    if options.percent_identity and options.kimura:
        raise ValueError("Percent identity and Kimura correction cannot be used together")
    if options.dealign and (options.mode == "profiles" or options.as_profile):
        raise ValueError("Removing gaps requires a regular sequence input")
    if options.as_profile and options.mode != "sequences":
        raise ValueError("Treat sequences as a profile is only used in sequences mode")
    matrix_requested = options.output_distances or options.percent_identity
    if options.tree_file and (options.distance_file or matrix_requested):
        raise ValueError("A supplied guide tree cannot be combined with matrix input or output")
    if options.tree_file and options.output_tree and not (options.iterations or options.auto_parameters):
        raise ValueError("Guide tree input and output require refinement iterations")
    if options.mode == "profiles" and (matrix_requested or options.output_tree or options.tree_file or options.distance_file):
        raise ValueError("Direct profile-to-profile alignment does not build or use a guide tree or distance matrix")

    format_name, extension = FORMATS[options.output_format]
    alignment_path = output / f"alignment.{extension}"
    command = [
        "clustalo", "--verbose", "--outfmt", format_name, "--outfile", str(alignment_path),
        "--iter", str(options.iterations), "--output-order", options.output_order, "--wrap", str(options.wrap),
        "--cluster-size", str(options.cluster_size), "--trans", str(options.transitivity),
        "--max-guidetree-iterations", str(options.guide_tree_cap), "--max-hmm-iterations", str(options.hmm_cap),
        "--threads", str(min(os.cpu_count() or 1, 4)),
    ]
    if options.sequence_type != "auto":
        command.extend(("--seqtype", options.sequence_type))
    if options.native_input_format != "auto":
        command.extend(("--infmt", FORMATS[options.native_input_format][0]))

    for flag, value in {
        "--dealign": options.dealign,
        "--is-profile": options.as_profile,
        "--full": options.full_matrix or matrix_requested,
        "--full-iter": options.full_iter or (matrix_requested and options.iterations > 0),
        "--pileup": options.pileup,
        "--use-kimura": options.kimura,
        "--percent-id": options.percent_identity,
        "--auto": options.auto_parameters,
        "--residuenumber": options.residue_numbers,
    }.items():
        if value:
            command.append(flag)

    uploads = {
        "--distmat-in": options.distance_file,
        "--guidetree-in": options.tree_file,
        "--hmm-in": options.hmm_file,
        "--pseudo": options.pseudo_file,
    }
    input_paths = write_inputs(options, directory)
    for flag, upload in uploads.items():
        if upload:
            path = directory / f"{flag.removeprefix('--')}.txt"
            path.write_bytes(read_upload(upload))
            input_paths[flag] = path
    for flag, path in input_paths.items():
        command.extend((flag, str(path)))

    requested = {}
    for flag, name, enabled in (
        ("--distmat-out", "distance-matrix.txt", matrix_requested),
        ("--guidetree-out", "guide-tree.nwk", options.output_tree),
        ("--clustering-out", "clustering.txt", options.output_clustering),
        ("--posterior-out", "posterior.txt", options.output_posterior),
    ):
        if enabled:
            path = output / name
            requested[name] = path
            command.extend((flag, str(path)))
    return command, alignment_path, requested


def align(options, output):
    output = output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="clustal-omega-") as tempdir:
        command, alignment_path, requested = configure(options, Path(tempdir), output)
        with (output / "run.log").open("w", encoding="utf-8") as log:
            log.write(f"Clustal Omega 1.2.4\nCommand: {shlex.join(command)}\n")
            log.flush()
            result = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT, check=False)
            log.write(f"\nExit status: {result.returncode}\n")
            for name, path in requested.items():
                if not path.exists():
                    log.write(f"Output not generated by this alignment mode: {name}\n")
    if result.returncode:
        raise RuntimeError("Clustal Omega exited with an error. See run.log.")
    if options.hmm_cap >= 0 and (not alignment_path.is_file() or not alignment_path.stat().st_size):
        raise RuntimeError("Clustal Omega did not write the alignment. See run.log.")
