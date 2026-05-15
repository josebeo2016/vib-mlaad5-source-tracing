#!/usr/bin/env python3
import argparse
import csv
import hashlib
import os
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
        writer = csv.writer(f)
        writer.writerows(rows)


def write_lines(path, lines):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        for line in lines:
            f.write(f"{line}\n")


def safe_symlink(src, dst):
    if dst.exists() or dst.is_symlink():
        if dst.is_symlink() and os.readlink(dst) == str(src):
            return
        raise FileExistsError(f"{dst} already exists and is not the expected symlink")
    dst.symlink_to(src, target_is_directory=True)


def main():
    parser = argparse.ArgumentParser(description="Prepare MLAAD v7 directory for ST_E2E dataloader")
    parser.add_argument("--mlaad-root", default="MLAAD", help="Source MLAAD directory")
    parser.add_argument("--out-dir", default="mlaad_v7", help="Output prepared data directory")
    parser.add_argument("--fake-protocol", default="MLAAD/protocol_v7.txt")
    parser.add_argument("--real-protocol", default="MLAAD/m_ailabs_v7_protocol.txt")
    parser.add_argument("--train-ratio", type=float, default=0.8)
    parser.add_argument("--dev-ratio", type=float, default=0.1)
    parser.add_argument("--use-existing-subsets", action="store_true",
                        help="Use subset field from protocol instead of deterministic split")
    parser.add_argument("--allow-missing", action="store_true",
                        help="Keep protocol entries even when the referenced audio is missing")
    args = parser.parse_args()

    mlaad_root = Path(args.mlaad_root).resolve()
    out_dir = Path(args.out_dir)
    fake_protocol = Path(args.fake_protocol)
    real_protocol = Path(args.real_protocol)

    rows = []
    seen = set()
    missing = []
    for protocol in [real_protocol, fake_protocol]:
        for path, subset, label in parse_protocol(protocol):
            if path in seen:
                continue
            seen.add(path)
            if not args.allow_missing and not (mlaad_root / path).exists():
                missing.append(path)
                continue
            if args.use_existing_subsets and subset in {"train", "dev", "eval"}:
                final_subset = subset
            else:
                final_subset = split_for_path(path, args.train_ratio, args.dev_ratio)
            rows.append((path, final_subset, label))

    bonafide = {"train": [], "dev": [], "eval": []}
    spoof = {"train": [], "dev": [], "eval": []}
    for path, subset, label in rows:
        if label == "bonafide":
            bonafide[subset].append(path)
        elif label == "spoof":
            src = source_from_path(path)
            spoof[subset].append([path, src, "unknown", "unknown", "True", src])
        else:
            raise ValueError(f"Unknown label: {label}")

    write_lines(out_dir / "protocol.txt", [f"{shlex.quote(p)} {s} {l}" for p, s, l in rows])
    write_lines(out_dir / "scp" / "bonafide_train.lst", bonafide["train"])
    write_lines(out_dir / "scp" / "bonafide_dev.lst", bonafide["dev"])
    write_csv(out_dir / "scp" / "spoof_train.lst", spoof["train"])
    write_csv(out_dir / "scp" / "spoof_dev.lst", spoof["dev"])
    write_csv(out_dir / "scp" / "eval.lst", [[p] for p, s, _ in rows if s == "eval"])

    safe_symlink(mlaad_root / "fake", out_dir / "fake")
    safe_symlink(mlaad_root / "M-AILABS", out_dir / "M-AILABS")

    print(f"Prepared {out_dir}")
    print(f"bonafide train/dev/eval: {len(bonafide['train'])}/{len(bonafide['dev'])}/{len(bonafide['eval'])}")
    print(f"spoof train/dev/eval: {len(spoof['train'])}/{len(spoof['dev'])}/{len(spoof['eval'])}")
    print(f"source classes train: {len({row[-1] for row in spoof['train']})}")
    if missing:
        print(f"skipped missing audio: {len(missing)}")
        for path in missing[:10]:
            print(f"  {path}")


if __name__ == "__main__":
    main()
