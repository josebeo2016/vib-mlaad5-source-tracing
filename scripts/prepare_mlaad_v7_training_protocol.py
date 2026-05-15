#!/usr/bin/env python3
import argparse
import csv
import hashlib
import json
import os
import re
import shlex
from pathlib import Path


def parse_protocol(path):
    rows = []
    with open(path) as f:
        for lineno, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            parts = shlex.split(line)
            if len(parts) != 3:
                raise ValueError(f"{path}:{lineno}: expected 3 fields, got {len(parts)}: {line}")
            rows.append(tuple(parts))
    return rows


def parse_label_markdown(path):
    labels = {}
    in_table = False
    for line in Path(path).read_text().splitlines():
        if line.startswith("| source | n | acoustic label | vocoder label |"):
            in_table = True
            continue
        if in_table and line.startswith("|---"):
            continue
        if not in_table:
            continue
        if not line.startswith("| `"):
            break
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        values = []
        for idx in (0, 2, 3):
            match = re.search(r"`([^`]+)`", cells[idx])
            if not match:
                raise ValueError(f"Cannot parse label cell: {cells[idx]}")
            values.append(match.group(1))
        source, acoustic, vocoder = values
        labels[source] = {"source": source, "acoustic": acoustic, "vocoder": vocoder}
    return labels


def split_for_path(path, train_ratio, dev_ratio):
    value = int(hashlib.md5(path.encode("utf-8")).hexdigest()[:8], 16) / 0xFFFFFFFF
    if value < train_ratio:
        return "train"
    if value < train_ratio + dev_ratio:
        return "dev"
    return "eval"


def source_from_path(path):
    parts = path.split("/")
    if len(parts) < 3 or parts[0] != "fake":
        return "-"
    return parts[2]


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="") as f:
        csv.writer(f).writerows(rows)


def write_lines(path, lines):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        for line in lines:
            f.write(f"{line}\n")


def write_class_file(path, values):
    with open(path, "w") as f:
        for idx, value in enumerate(values):
            f.write(f"{idx},{value}\n")


def safe_symlink(src, dst):
    if dst.exists() or dst.is_symlink():
        if dst.is_symlink() and os.readlink(dst) == str(src):
            return
        raise FileExistsError(f"{dst} already exists and is not the expected symlink")
    dst.symlink_to(src, target_is_directory=True)


def main():
    parser = argparse.ArgumentParser(description="Prepare MLAAD v7 training protocols with reviewed labels")
    parser.add_argument("--mlaad-root", default="MLAAD")
    parser.add_argument("--out-dir", default="mlaad_v7")
    parser.add_argument("--fake-protocol", default="MLAAD/protocol_v7.txt")
    parser.add_argument("--real-protocol", default="MLAAD/m_ailabs_v7_protocol.txt")
    parser.add_argument("--labels-md", default="docs/mlaad_v7_source_label_corrected.md")
    parser.add_argument("--train-ratio", type=float, default=0.8)
    parser.add_argument("--dev-ratio", type=float, default=0.1)
    parser.add_argument("--use-existing-subsets", action="store_true")
    parser.add_argument("--allow-missing", action="store_true")
    args = parser.parse_args()

    mlaad_root = Path(args.mlaad_root).resolve()
    out_dir = Path(args.out_dir)
    labels = parse_label_markdown(args.labels_md)

    rows = []
    seen = set()
    missing_audio = []
    for protocol in [Path(args.real_protocol), Path(args.fake_protocol)]:
        for rel_path, subset, label in parse_protocol(protocol):
            if rel_path in seen:
                continue
            seen.add(rel_path)
            if not args.allow_missing and not (mlaad_root / rel_path).exists():
                missing_audio.append(rel_path)
                continue
            if args.use_existing_subsets and subset in {"train", "dev", "eval"}:
                final_subset = subset
            else:
                final_subset = split_for_path(rel_path, args.train_ratio, args.dev_ratio)
            rows.append((rel_path, final_subset, label))

    bonafide = {"train": [], "dev": [], "eval": []}
    spoof = {"train": [], "dev": [], "eval": []}
    sources = set()
    for rel_path, subset, label in rows:
        if label == "bonafide":
            bonafide[subset].append(rel_path)
        elif label == "spoof":
            source = source_from_path(rel_path)
            if source not in labels:
                raise ValueError(f"Missing acoustic/vocoder label for source: {source}")
            source_label = labels[source]
            sources.add(source)
            spoof[subset].append([
                rel_path,
                source_label["acoustic"],
                source_label["vocoder"],
                source_label["vocoder"],
                "True",
                source,
            ])
        else:
            raise ValueError(f"Unknown protocol label: {label}")

    write_lines(out_dir / "protocol.txt", [f"{shlex.quote(p)} {s} {l}" for p, s, l in rows])
    write_lines(out_dir / "scp" / "bonafide_train.lst", bonafide["train"])
    write_lines(out_dir / "scp" / "bonafide_dev.lst", bonafide["dev"])
    write_csv(out_dir / "scp" / "spoof_train.lst", spoof["train"])
    write_csv(out_dir / "scp" / "spoof_dev.lst", spoof["dev"])
    write_csv(out_dir / "scp" / "eval.lst", [[p] for p, s, _ in rows if s == "eval"])

    safe_symlink(mlaad_root / "fake", out_dir / "fake")
    safe_symlink(mlaad_root / "M-AILABS", out_dir / "M-AILABS")

    label_dir = out_dir / "labels"
    label_dir.mkdir(parents=True, exist_ok=True)
    source_rows = [labels[source] for source in sorted(sources)]
    with open(label_dir / "source_to_acoustic_vocoder.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["source", "acoustic", "vocoder"])
        writer.writeheader()
        writer.writerows(source_rows)
    with open(label_dir / "source_to_acoustic_vocoder.json", "w") as f:
        json.dump({row["source"]: row for row in source_rows}, f, indent=2, ensure_ascii=False)

    acoustic_classes = ["bonafide"] + sorted({row["acoustic"] for row in source_rows})
    vocoder_classes = ["bonafide"] + sorted({row["vocoder"] for row in source_rows})
    write_class_file(label_dir / "acoustic_classes.csv", acoustic_classes)
    write_class_file(label_dir / "vocoder_classes.csv", vocoder_classes)

    print(f"Prepared {out_dir}")
    print(f"bonafide train/dev/eval: {len(bonafide['train'])}/{len(bonafide['dev'])}/{len(bonafide['eval'])}")
    print(f"spoof train/dev/eval: {len(spoof['train'])}/{len(spoof['dev'])}/{len(spoof['eval'])}")
    print(f"sources: {len(sources)}")
    print(f"acoustic classes including bonafide: {len(acoustic_classes)}")
    print(f"vocoder classes including bonafide: {len(vocoder_classes)}")
    if missing_audio:
        print(f"skipped missing audio: {len(missing_audio)}")
        for rel_path in missing_audio[:10]:
            print(f"  {rel_path}")


if __name__ == "__main__":
    main()
