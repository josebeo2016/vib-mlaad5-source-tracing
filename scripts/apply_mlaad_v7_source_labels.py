#!/usr/bin/env python3
import argparse
import csv
import json
import re
from pathlib import Path


def parse_corrected_markdown(path):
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
        if len(cells) < 4:
            continue
        values = []
        for idx in (0, 2, 3):
            match = re.search(r"`([^`]+)`", cells[idx])
            if not match:
                raise ValueError(f"Cannot parse label cell: {cells[idx]}")
            values.append(match.group(1))
        source, acoustic, vocoder = values
        labels[source] = {"source": source, "acoustic": acoustic, "vocoder": vocoder}
    return labels


def read_spoof_scp(path):
    with open(path, newline="") as f:
        rows = list(csv.reader(f))
    parsed = []
    for row in rows:
        if not row:
            continue
        if len(row) == 6:
            source = row[5]
        elif len(row) >= 5:
            source = row[0].split("/")[2]
        else:
            raise ValueError(f"Unexpected row in {path}: {row}")
        parsed.append({"path": row[0], "source": source, "e2e": row[4] if len(row) >= 5 else "True"})
    return parsed


def write_spoof_scp(path, rows, labels):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        for row in rows:
            label = labels[row["source"]]
            writer.writerow([
                row["path"],
                label["acoustic"],
                label["vocoder"],
                label["vocoder"],
                row["e2e"],
                row["source"],
            ])


def write_class_file(path, values):
    with open(path, "w") as f:
        for idx, value in enumerate(values):
            f.write(f"{idx},{value}\n")


def main():
    parser = argparse.ArgumentParser(description="Apply reviewed MLAAD v7 source labels")
    parser.add_argument("--data-dir", default="mlaad_v7")
    parser.add_argument("--labels-md", default="docs/mlaad_v7_source_label_corrected.md")
    args = parser.parse_args()

    data_dir = Path(args.data_dir)
    labels = parse_corrected_markdown(args.labels_md)
    rows_by_split = {
        "train": read_spoof_scp(data_dir / "scp" / "spoof_train.lst"),
        "dev": read_spoof_scp(data_dir / "scp" / "spoof_dev.lst"),
    }
    sources = sorted({row["source"] for rows in rows_by_split.values() for row in rows})
    missing = sorted(set(sources) - set(labels))
    extra = sorted(set(labels) - set(sources))
    if missing:
        raise ValueError(f"Missing labels for sources: {missing}")

    for split, rows in rows_by_split.items():
        write_spoof_scp(data_dir / "scp" / f"spoof_{split}.lst", rows, labels)

    out_dir = data_dir / "labels"
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / "source_to_acoustic_vocoder.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["source", "acoustic", "vocoder"])
        writer.writeheader()
        for source in sources:
            writer.writerow(labels[source])
    with open(out_dir / "source_to_acoustic_vocoder.json", "w") as f:
        json.dump({source: labels[source] for source in sources}, f, indent=2, ensure_ascii=False)

    acoustic_classes = ["bonafide"] + sorted({labels[source]["acoustic"] for source in sources})
    vocoder_classes = ["bonafide"] + sorted({labels[source]["vocoder"] for source in sources})
    write_class_file(out_dir / "acoustic_classes.csv", acoustic_classes)
    write_class_file(out_dir / "vocoder_classes.csv", vocoder_classes)

    print(f"Applied labels to {data_dir}")
    print(f"sources: {len(sources)}")
    print(f"acoustic classes including bonafide: {len(acoustic_classes)}")
    print(f"vocoder classes including bonafide: {len(vocoder_classes)}")
    if extra:
        print(f"unused labels in markdown: {len(extra)}")


if __name__ == "__main__":
    main()
