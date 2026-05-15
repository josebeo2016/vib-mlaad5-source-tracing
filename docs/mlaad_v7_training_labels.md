# MLAAD v7 Training Labels

Current `mlaad_v7/scp/spoof_train.lst` and `mlaad_v7/scp/spoof_dev.lst` use this format:

```text
path,acoustic,vocoder,vocoder2,e2e,source
```

`acoustic` and `vocoder` are derived from `docs/mlaad_v7_source_label_corrected.md`.
`vocoder2` is currently set equal to `vocoder` because training target only needs acoustic tracing and vocoder tracing.
`source` preserves the original synthesizer directory name.

## Generated Artifacts

- `mlaad_v7/labels/source_to_acoustic_vocoder.csv`
- `mlaad_v7/labels/source_to_acoustic_vocoder.json`
- `mlaad_v7/labels/acoustic_classes.csv`
- `mlaad_v7/labels/vocoder_classes.csv`

## Class Counts

- Acoustic tracing: 34 classes including `bonafide`.
- Vocoder tracing: 22 classes including `bonafide`.

## Rebuild Labels

If `mlaad_v7` is rebuilt from protocol, apply reviewed labels again:

```bash
conda run -n fairseq python scripts/apply_mlaad_v7_source_labels.py \
  --data-dir mlaad_v7 \
  --labels-md docs/mlaad_v7_source_label_corrected.md
```

## Train Acoustic Tracing

```bash
conda run -n fairseq python train_ST.py \
  --config configs/ST_E2E_augall_wav2vec2_vib_gelu_sclnormal_mlaad_v7_acoustic.yaml \
  --database_path ./mlaad_v7 \
  --batch_size 1 \
  --padding_type repeat \
  --comment mlaad_v7_acoustic
```

## Train Vocoder Tracing

```bash
conda run -n fairseq python train_ST.py \
  --config configs/ST_E2E_augall_wav2vec2_vib_gelu_sclnormal_mlaad_v7_vocoder.yaml \
  --database_path ./mlaad_v7 \
  --batch_size 1 \
  --padding_type repeat \
  --comment mlaad_v7_vocoder
```
