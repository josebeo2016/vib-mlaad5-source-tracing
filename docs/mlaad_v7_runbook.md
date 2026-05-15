# MLAAD v7 Data And Training Runbook

Environment: `conda run -n fairseq`

Frontend: `model/wav2vec2_vib_gelu.py` imports `SSLModel` from `model/wav2vec2_128.py`, i.e. `facebook/wav2vec2-xls-r-300m`.

## GPU/MIG Assignment

From `nvidia-smi -L`, GPU 1 exposes:

- `MIG-46b32d1b-f775-5b7d-a987-fb8ebc049494`
- `MIG-57de94a5-be15-5b5a-b67e-e118352d8a59`

Current assignment:

- Acoustic tracing: `MIG-46b32d1b-f775-5b7d-a987-fb8ebc049494`
- Vocoder tracing: `MIG-57de94a5-be15-5b5a-b67e-e118352d8a59`

## Data Processing

Rebuild `mlaad_v7` protocols and labels from raw MLAAD protocols plus reviewed source labels:

```bash
conda run -n fairseq python scripts/prepare_mlaad_v7_training_protocol.py \
  --mlaad-root MLAAD \
  --out-dir mlaad_v7 \
  --fake-protocol MLAAD/protocol_v7.txt \
  --real-protocol MLAAD/m_ailabs_v7_protocol.txt \
  --labels-md docs/mlaad_v7_source_label_corrected.md
```

Expected output:

```text
bonafide train/dev/eval: 161149/19892/19955
spoof train/dev/eval: 160993/20125/19882
sources: 101
acoustic classes including bonafide: 34
vocoder classes including bonafide: 22
skipped missing audio: 4
```

Validate labels and inferred classes:

```bash
conda run -n fairseq python -c "import csv; a=set(); v=set(); s=set(); bad=0
for f in ['mlaad_v7/scp/spoof_train.lst','mlaad_v7/scp/spoof_dev.lst']:
 for r in csv.reader(open(f)):
  if len(r)!=6: bad+=1
  else: a.add(r[1]); v.add(r[2]); s.add(r[5])
print('bad_rows',bad,'sources',len(s),'acoustic',len(a),'vocoder',len(v),'unknown_acoustic',sorted(x for x in a if 'unknown' in x.lower()),'unknown_vocoder',sorted(x for x in v if 'unknown' in x.lower()))"
```

## Training Commands

Acoustic tracing tmux session:

```bash
tmux new-session -d -s mlaad_v7_acoustic "cd /nvme1/phucdt/vib-mlaad5-source-tracing && PYTHONUNBUFFERED=1 CUDA_VISIBLE_DEVICES=MIG-46b32d1b-f775-5b7d-a987-fb8ebc049494 conda run --no-capture-output -n fairseq python -u train_ST.py --config configs/ST_E2E_augall_wav2vec2_vib_gelu_sclnormal_mlaad_v7_acoustic.yaml --database_path ./mlaad_v7 --batch_size 1 --padding_type repeat --max_lr 1e-4 --min_lr 1e-6 --comment mlaad_v7_acoustic_wav2vec2_128 --num_epochs 80 2>&1 | tee -a logs/training/mlaad_v7_acoustic_wav2vec2_128.log"
```

Vocoder tracing tmux session:

```bash
tmux new-session -d -s mlaad_v7_vocoder "cd /nvme1/phucdt/vib-mlaad5-source-tracing && PYTHONUNBUFFERED=1 CUDA_VISIBLE_DEVICES=MIG-57de94a5-be15-5b5a-b67e-e118352d8a59 conda run --no-capture-output -n fairseq python -u train_ST.py --config configs/ST_E2E_augall_wav2vec2_vib_gelu_sclnormal_mlaad_v7_vocoder.yaml --database_path ./mlaad_v7 --batch_size 1 --padding_type repeat --max_lr 1e-4 --min_lr 1e-6 --comment mlaad_v7_vocoder_wav2vec2_128 --num_epochs 80 2>&1 | tee -a logs/training/mlaad_v7_vocoder_wav2vec2_128.log"
```

## Monitoring

```bash
tmux list-sessions
tmux attach -t mlaad_v7_acoustic
tmux attach -t mlaad_v7_vocoder
tail -f logs/training/mlaad_v7_acoustic_wav2vec2_128.log
tail -f logs/training/mlaad_v7_vocoder_wav2vec2_128.log
```

Detach from tmux: `Ctrl-b d`.

## Current Sessions

Started on 2026-05-14:

- `mlaad_v7_acoustic`
- `mlaad_v7_vocoder`
