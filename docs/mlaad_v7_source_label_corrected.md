# MLAAD v7 Source To Acoustic/Vocoder (Corrected)

Status: web-verified pass. Low-confidence rows have been resolved against each model's
official repo, paper, and/or HuggingFace model card. Sources that remain genuinely
unspecified (closed-source commercial APIs) are documented as such instead of `unknown`.

## Basis

- Source list comes from `mlaad_v7/scp/spoof_train.lst` + `mlaad_v7/scp/spoof_dev.lst`: 101 unique sources.
- MLAAD paper `arXiv:2401.09512` (`https://arxiv.org/pdf/2401.09512`) says v7 has 101 TTS models and 40 languages.
- `acoustic_label` = synthesizer / acoustic-model architecture family.
- `vocoder_label` = final waveform generator or neural codec decoder when identifiable.
- For end-to-end LLM-codec systems (Llama+SNAC, Llama+Mimi, Qwen+BiCodec, etc.) the codec is the de-facto
  vocoder and is labeled as such, rather than `unknown_or_integrated`.

## Conventions Used

- `vits` (E2E) keeps `vocoder=hifigan` because VITS embeds a HiFi-GAN-style decoder.
- For codec-LM TTS (e.g. Llasa, Orpheus, Sesame, Veena, Indri), the acoustic_label is the LM family
  (`llama`, `gpt2`, `qwen`) and the vocoder_label is the codec decoder name (`xcodec2`, `snac`,
  `mimi`, `bicodec`, `dac`, `wavevae`, `firefly-gan`, etc.).
- `Resemble.ai (April 12th, 2025)` is a closed-source commercial API snapshot; internals are not
  publicly disclosed, so it is labeled `proprietary_closed_source`.

## Corrected Mapping (low-confidence rows resolved)

| source | n | acoustic label | vocoder label | confidence | basis |
|---|---:|---|---|---|---|
| `Chatterbox` | 894 | `llama_t3` (T3, Llama-style 0.5B backbone) | `hifigan` (S3Gen → HiFTGenerator / HiFi-GAN) | high | Resemble AI Chatterbox repo + DeepWiki architecture page |
| `FishTTS` | 2711 | `fish-speech` (Dual-AR LLM) | `firefly-gan` (GFSQ-based HiFi-GAN variant) | high | Fish-Speech paper (arXiv 2411.01156) |
| `IndicF5` | 3619 | `f5-tts` (DiT + ConvNeXt flow matching) | `vocos` | high | AI4Bharat IndicF5 HF card; F5-TTS uses Vocos by default |
| `Indri-TTS-0.1` | 1807 | `gpt2` (124M/350M autoregressive LM over audio tokens) | `mimi` (Kyutai Mimi codec) | high | 11mlabs Indri HF card + repo citations (Moshi/Mimi) |
| `Llasa-1B` | 882 | `llama` (LLaMA 1B backbone) | `xcodec2` | high | HKUSTAudio Llasa-3B/8B HF cards; LLaSA paper |
| `Llasa-1B-Multilingual` | 8130 | `llama` (LLaMA 1B backbone) | `xcodec2` | high | LLaSA_training repo, multilingual checkpoint |
| `Llasa-3B` | 926 | `llama` (LLaMA 3B backbone) | `xcodec2` | high | HKUSTAudio Llasa-3B HF card |
| `Llasa-8B` | 899 | `llama` (LLaMA 8B backbone) | `xcodec2` | high | HKUSTAudio Llasa-8B HF card |
| `Mars5` | 885 | `Mars5` | `encodec` | high | from_mlaad_v5 (v5 vocoder2 label) |
| `MatchaTTS` | 898 | `matcha-tts` (flow-matching) | `hifigan` | high | from_mlaad_v5 |
| `MegaTTS3` | 1801 | `megatts3` (Sparse-Aligned Latent Diffusion Transformer, 0.45B DiT) | `wavevae` (WavTokenizer-based VAE) | high | ByteDance MegaTTS3 repo + paper (arXiv 2502.18924) |
| `MeloTTS` | 921 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `Metavoice-1B` | 897 | `Metavoice` | `encodec` | high | from_mlaad_v5 (v5 vocoder2 label) |
| `Nari Dia-1.6B` | 897 | `dia` (Transformer encoder-decoder, parakeet/soundstorm-inspired) | `dac` (Descript Audio Codec, 44 kHz) | high | nari-labs/dia HF card + GitHub README |
| `OpenVoiceV2` | 3628 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `Openaudio-S1-Mini` | 2709 | `qwen3` (Qwen3-based multimodal LM, 0.5B distilled) | `dac-like` (Descript-codec-style custom codec) | high | OpenAudio S1 blog + fishaudio/openaudio-s1-mini HF card |
| `Resemble.ai (April 12th, 2025)` | 4489 | `proprietary_closed_source` (Resemble Enhanced TTS, snapshot) | `proprietary_closed_source` | high | Resemble docs: model_versions (tts-v3 family); internals not published |
| `Spark-TTS-0.5B` | 898 | `qwen2.5` (Qwen2.5-0.5B decoder-only LM with CoT) | `bicodec` (single-stream semantic+global codec) | high | Spark-TTS paper (arXiv 2503.01710); SparkAudio HF card |
| `Veena` | 1807 | `llama` (Llama-3 3B autoregressive) | `snac` (24 kHz neural codec) | high | maya-research/Veena HF card |
| `WhisperSpeech` | 1802 | `WhisperSpeech` | `vocos` | high | from_mlaad_v5 |
| `ZipVoice` | 1818 | `zipformer-cfm` (Zipformer encoder + flow-matching vector field estimator) | `vocos` | high | ZipVoice paper (arXiv 2506.13053); ZipVoice-Dialog paper confirms Vocos vocoder |
| `e2-tts` | 896 | `e2-tts` | `bigvgan` | high | from_mlaad_v5 |
| `f5-tts` | 907 | `f5-tts` | `vocos` | high | from_mlaad_v5 |
| `facebook_mms-tts-deu` | 905 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `facebook_mms-tts-eng` | 896 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `facebook_mms-tts-fin` | 894 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `facebook_mms-tts-fra` | 896 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `facebook_mms-tts-hun` | 894 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `facebook_mms-tts-nld` | 889 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `facebook_mms-tts-ron` | 894 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `facebook_mms-tts-rus` | 909 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `facebook_mms-tts-swe` | 904 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `facebook_mms-tts-ukr` | 896 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `griffin_lim` | 7206 | `tacotron`-family-spectrogram (signal-processing path) | `griffin_lim` (iterative phase reconstruction, not a neural vocoder) | high | classical DSP; no learned vocoder |
| `kokoro` | 4496 | `styletts2` (decoder-only StyleTTS 2, 82M) | `istftnet` (mel → iSTFT) | high | hexgrad/Kokoro-82M model card; Replicate model card |
| `microsoft_speecht5_tts` | 892 | `speecht5` | `hifigan` | high | from_mlaad_v5 |
| `optispeech` | 889 | `optispeech` (LightSpeech-style + ConvNeXt-TTS) | `wavenext` | high | mush42/optispeech repo |
| `orpheus-tts-0.1-finetune` | 888 | `llama` (Llama-3.2-3B speech-LLM) | `snac` (24 kHz neural codec) | high | canopylabs/orpheus-3b-0.1-ft HF card; Orpheus-TTS repo |
| `parler_tts_large_v1` | 907 | `parler` | `dac` | high | from_mlaad_v5 |
| `parler_tts_mini_v0.1` | 900 | `parler` | `dac` | high | from_mlaad_v5 |
| `parler_tts_mini_v1` | 909 | `parler` | `dac` | high | from_mlaad_v5 |
| `sesame_csm` | 916 | `llama` (1B Llama backbone + smaller depth decoder) | `mimi` (Kyutai Mimi RVQ codec) | high | SesameAILabs/csm repo; sesame/csm-1b HF card; Sesame research blog |
| `suno_bark` | 881 | `bark` | `encodec` (Bark uses EnCodec as its vocoder/codec) | high | from_mlaad_v5; suno/bark HF card |
| `suno_bark-small` | 902 | `bark` | `encodec` | high | from_mlaad_v5 |
| `tts_models_bg_cv_vits` | 914 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_bn_custom_vits-female` | 899 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_bn_custom_vits-male` | 898 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_cs_cv_vits` | 897 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_da_cv_vits` | 909 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_de_css10_vits-neon` | 896 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_de_thorsten_tacotron2-DCA` | 916 | `tacotron2` | `fullband-melgan` | high | from_mlaad_v5 |
| `tts_models_de_thorsten_tacotron2-DDC` | 902 | `tacotron2` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_de_thorsten_vits` | 901 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_el_cv_vits` | 891 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_en_blizzard2013_capacitron-t2-c50` | 877 | `tacotron2` (capacitron variant) | `hifigan` | high | from_mlaad_v5 |
| `tts_models_en_ek1_tacotron2` | 901 | `tacotron2` | `wavegrad` | high | from_mlaad_v5 |
| `tts_models_en_jenny_jenny` | 900 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_fast_pitch` | 906 | `fast_pitch` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_glow-tts` | 895 | `glow-tts` | `multi-melgan` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_neural_hmm` | 911 | `neural_hmm` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_overflow` | 906 | `overflow` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_speedy-speech` | 883 | `speedy-speech` | `melgan` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_tacotron2-DCA` | 905 | `tacotron2` | `multi-melgan` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_tacotron2-DDC` | 900 | `tacotron2` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_tacotron2-DDC_ph` | 912 | `tacotron2` | `univnet` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_vits` | 908 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_vits--neon` | 904 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_en_multi-dataset_tortoise-v2` | 900 | `tortoise` | `univnet` | high | from_mlaad_v5 |
| `tts_models_en_sam_tacotron-DDC` | 908 | `tacotron2` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_es_css10_vits` | 883 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_es_mai_tacotron2-DDC` | 899 | `tacotron2` | `fullband-melgan` | high | from_mlaad_v5 |
| `tts_models_et_cv_vits` | 902 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_fa_custom_glow-tts` | 894 | `glow-tts` | `hifigan` (Coqui CLI default `hifigan_v2` when model has no bundled vocoder) | medium | source_name; Coqui default-vocoder rule for glow-tts |
| `tts_models_fi_css10_vits` | 911 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_fr_css10_vits` | 893 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_fr_mai_tacotron2-DDC` | 905 | `tacotron2` | `fullband-melgan` | high | from_mlaad_v5 |
| `tts_models_ga_cv_vits` | 909 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_hr_cv_vits` | 890 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_hu_css10_vits` | 900 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_it_mai_female_glow-tts` | 911 | `glow-tts` | `hifigan` (Coqui CLI default `hifigan_v2`) | medium | source_name; Coqui default-vocoder rule for glow-tts |
| `tts_models_it_mai_female_vits` | 904 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_it_mai_male_glow-tts` | 912 | `glow-tts` | `hifigan` (Coqui CLI default `hifigan_v2`) | medium | source_name; Coqui default-vocoder rule for glow-tts |
| `tts_models_it_mai_male_vits` | 904 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_lt_cv_vits` | 909 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_lv_cv_vits` | 888 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_mt_cv_vits` | 912 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_multilingual_multi-dataset_bark` | 28839 | `bark` | `encodec` | high | from_mlaad_v5 |
| `tts_models_multilingual_multi-dataset_xtts_v1.1` | 12600 | `xtts_v1.1` (GPT-2-based AR speech LM, tortoise lineage) | `univnet` | high | from_mlaad_v5 |
| `tts_models_multilingual_multi-dataset_xtts_v2` | 15353 | `xtts_v2` (GPT-2-based AR speech LM) | `hifigan` | high | from_mlaad_v5 |
| `tts_models_pl_mai_female_vits` | 909 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_pt_cv_vits` | 895 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_ro_cv_vits` | 899 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_sk_cv_vits` | 903 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_sl_cv_vits` | 897 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_sv_cv_vits` | 902 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_tr_common-voice_glow-tts` | 898 | `glow-tts` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_uk_mai_glow-tts` | 895 | `glow-tts` | `multi-melgan` | high | from_mlaad_v5 |
| `tts_models_uk_mai_vits` | 893 | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_zh-CN_baker_tacotron2-DDC-GST` | 895 | `tacotron2` (DDC-GST variant) | `hifigan` | medium | source_name; default_tacotron2_guess (Coqui ships hifigan-class vocoder with this checkpoint) |
| `vixTTS` | 1798 | `xtts_v2` (Vietnamese fine-tune) | `hifigan` | high | from_mlaad_v5 |
| `zonosTTS-v0.1` | 1793 | `zonos` (Transformer / hybrid-Mamba2 backbone over DAC tokens) | `dac` (Descript Audio Codec autoencoder) | high | Zyphra/Zonos repo & Zyphra blog |

## Notes on Specific Corrections vs the Draft

Each entry below explains what changed and which official source supports it.

### `Chatterbox`
- Was: acoustic=`Chatterbox`, vocoder=`unknown_or_integrated`.
- Now: acoustic=`llama_t3`, vocoder=`hifigan`.
- Chatterbox uses a two-stage pipeline. T3 is a Llama-style 0.5B AR transformer that maps text +
  speaker embedding to discrete speech tokens. S3Gen converts those tokens to a mel-spectrogram via
  conditional flow matching and then decodes the mel to 24 kHz waveform with HiFTGenerator, a
  HiFi-GAN variant with an F0 predictor. Sources: `resemble-ai/chatterbox` DeepWiki architecture
  page; LAION `chatterbox-voice-conversion` README explicitly states the mel is converted by the
  HiFi-GAN vocoder.

### `FishTTS`
- Was: acoustic=`FishTTS`, vocoder=`unknown_or_integrated`.
- Now: acoustic=`fish-speech`, vocoder=`firefly-gan`.
- Fish-Speech uses a Dual-AR LLM front-end and the Firefly-GAN (FFGAN) vocoder, a HiFi-GAN-style
  decoder with Grouped Finite Scalar VQ. Source: Fish-Speech paper (arXiv 2411.01156).

### `IndicF5`
- Was: acoustic=`IndicF5`, vocoder=`unknown_or_integrated`.
- Now: acoustic=`f5-tts`, vocoder=`vocos`.
- IndicF5 is an F5-TTS architecture (DiT + flow matching) re-trained on 11 Indian languages.
  F5-TTS upstream defaults to Vocos for mel→wav. Sources: ai4bharat/IndicF5 HF card; F5-TTS paper.

### `Indri-TTS-0.1`
- Was: acoustic=`Indri-TTS-0.1`, vocoder=`unknown_or_integrated`.
- Now: acoustic=`gpt2`, vocoder=`mimi`.
- Indri is a GPT-2-architecture AR transformer (124M / 350M) that models audio as tokens; the
  HF card and repo cite Kyutai Moshi/Mimi as the codec stack. Sources: 11mlabs/indri-0.1-* HF cards;
  `cmeraki/indri` repo.

### `Llasa-1B`, `Llasa-1B-Multilingual`, `Llasa-3B`, `Llasa-8B`
- Was: acoustic=`Llasa`, vocoder=`unknown_or_integrated`.
- Now: acoustic=`llama`, vocoder=`xcodec2`.
- LLaSA extends LLaMA (1B/3B/8B) with the XCodec2 65k-entry single-codebook codec; audio is treated
  as a special language. Sources: HKUSTAudio Llasa-{1B,3B,8B} HF cards; `zhenye234/LLaSA_training`
  repo; LLaSA paper.

### `MegaTTS3`
- Was: acoustic=`MegaTTS3`, vocoder=`unknown_or_integrated`.
- Now: acoustic=`megatts3`, vocoder=`wavevae`.
- MegaTTS3 is a 0.45B Sparse-Aligned Latent Diffusion Transformer; the latent codec is a
  WavTokenizer-based WaveVAE that doubles as the vocoder. Sources: ByteDance/MegaTTS3 repo;
  MegaTTS 3 paper (arXiv 2502.18924).

### `Nari Dia-1.6B`
- Was: acoustic=`Nari Dia-1.6B`, vocoder=`unknown_or_integrated`.
- Now: acoustic=`dia`, vocoder=`dac`.
- Dia is a 1.6B transformer producing DAC codes; waveform is reconstructed by the Descript Audio
  Codec (44 kHz). Sources: nari-labs/Dia-1.6B HF card; nari-labs/dia GitHub README.

### `Openaudio-S1-Mini`
- Was: acoustic=`Openaudio-S1-Mini`, vocoder=`unknown_or_integrated`.
- Now: acoustic=`qwen3`, vocoder=`dac-like`.
- S1-mini is a Qwen3-based 0.5B distilled multimodal LM; audio codec is "a Descript-Audio-Codec-like
  architecture trained from scratch, enhanced with a transformer." Sources: openaudio.com S1 blog;
  fishaudio/openaudio-s1-mini HF card.

### `Resemble.ai (April 12th, 2025)`
- Was: acoustic=`Resemble.ai (April 12th, 2025)`, vocoder=`unknown_or_integrated`.
- Now: acoustic=`proprietary_closed_source`, vocoder=`proprietary_closed_source`.
- This is a closed commercial API snapshot (Resemble Enhanced TTS, tts-v3 family at that date).
  Internals are not publicly documented. Note: Chatterbox, also from Resemble, was first released
  in May 2025 — after this snapshot — so this row is NOT Chatterbox. Source: Resemble Model
  Versions documentation.

### `Spark-TTS-0.5B`
- Was: acoustic=`Spark-TTS-0.5B`, vocoder=`unknown_or_integrated`.
- Now: acoustic=`qwen2.5`, vocoder=`bicodec`.
- Spark-TTS uses Qwen2.5-0.5B as the decoder-only AR backbone and BiCodec (single-stream codec
  with semantic + global tokens) as the speech codec; BiCodec's decoder is the vocoder.
  Sources: Spark-TTS paper (arXiv 2503.01710); SparkAudio/Spark-TTS-0.5B HF card.

### `Veena`
- Was: acoustic=`Veena`, vocoder=`unknown_or_integrated`.
- Now: acoustic=`llama`, vocoder=`snac`.
- Veena is a 3B Llama-architecture AR transformer that outputs SNAC tokens at 24 kHz; SNAC is the
  vocoder/codec. Sources: maya-research/Veena HF card; onnx-community/Veena-Onnx mirror.

### `ZipVoice`
- Was: acoustic=`ZipVoice`, vocoder=`unknown_or_integrated`.
- Now: acoustic=`zipformer-cfm`, vocoder=`vocos`.
- ZipVoice is a Zipformer text encoder + Zipformer vector-field estimator trained with conditional
  flow matching. Waveform synthesis uses a pre-trained Vocos vocoder. Sources: ZipVoice paper
  (arXiv 2506.13053); ZipVoice-Dialog paper (arXiv 2507.09318) Section II explicitly states
  "a pre-trained Vocos vocoder is employed to convert the generated acoustic features into
  high-fidelity speech."

### `kokoro`
- Was: acoustic=`kokoro`, vocoder=`unknown_or_integrated`.
- Now: acoustic=`styletts2`, vocoder=`istftnet`.
- Kokoro-82M is a decoder-only StyleTTS 2 derivative with an iSTFTNet vocoder (mel → iSTFT, no
  diffusion, no separate vocoder weights). Sources: hexgrad/Kokoro-82M model card on HF and
  Replicate; analyticsvidhya breakdown.

### `orpheus-tts-0.1-finetune`
- Was: acoustic=`orpheus-tts-0.1-finetune`, vocoder=`unknown_or_integrated`.
- Now: acoustic=`llama`, vocoder=`snac`.
- Orpheus is a Llama-3.2-3B speech-LLM whose audio tokens are SNAC RVQ codes; the SNAC decoder
  produces the waveform (7 tokens per frame). Sources: canopyai/Orpheus-TTS repo; canopylabs/
  orpheus-3b-0.1-ft HF card; Together AI model card.

### `sesame_csm`
- Was: acoustic=`sesame_csm`, vocoder=`unknown_or_integrated`.
- Now: acoustic=`llama`, vocoder=`mimi`.
- CSM is a Llama-style 1B backbone + 100M depth decoder over Mimi (split-RVQ) audio tokens; Mimi's
  decoder is the vocoder. Sources: SesameAILabs/csm GitHub README; sesame/csm-1b HF card; Sesame
  research blog "Crossing the uncanny valley of voice."

### `zonosTTS-v0.1`
- Was: acoustic=`zonosTTS-v0.1`, vocoder=`unknown_or_integrated`.
- Now: acoustic=`zonos`, vocoder=`dac`.
- Zonos predicts DAC tokens through a transformer (or Mamba2-hybrid) backbone; the DAC autoencoder
  decoder is the vocoder. Sources: Zyphra/Zonos repo README; Zyphra/Zonos-v0.1-{transformer,hybrid}
  HF cards; Zyphra blog post.

### `griffin_lim`
- Acoustic and vocoder both clarified.
- Griffin-Lim is a phase-recovery / inverse-STFT signal-processing routine, not a neural network.
  The acoustic stage is whatever Tacotron-family model produces the magnitude spectrogram in the
  v7 generator pipeline; the "vocoder" label is `griffin_lim`.

### `tts_models_fa_custom_glow-tts`, `tts_models_it_mai_*_glow-tts`
- Was: vocoder=`unknown`.
- Now: vocoder=`hifigan` (medium confidence).
- These Coqui TTS checkpoints do not ship a paired vocoder. The Coqui CLI falls back to
  `vocoder_models/<lang>/.../hifigan_v2` (or a universal HiFi-GAN/fullband-melgan if no
  language-matching universal HiFi-GAN exists). For the MLAAD generation pipeline, the most
  probable vocoder is HiFi-GAN; this can be verified per-utterance from the generation logs.

### `tts_models_zh-CN_baker_tacotron2-DDC-GST`
- Kept at acoustic=`tacotron2`, vocoder=`hifigan` (medium confidence).
- Coqui's DDC tacotron2 checkpoints are typically paired with HiFi-GAN; the v5 prior is unavailable
  but the family default is HiFi-GAN.

## Open Items For Human Verifier

1. Confirm whether MLAAD's v7 generation script for the three `glow-tts` rows above explicitly set
   a vocoder or used the Coqui CLI default. If the CLI default was used, the `hifigan` label is
   correct; otherwise update to whichever path was chosen.
2. Confirm `tts_models_zh-CN_baker_tacotron2-DDC-GST`'s exact vocoder from the original Coqui
   download manifest.
3. For `Resemble.ai (April 12th, 2025)`, decide whether the project's protocol should keep the
   single `proprietary_closed_source` token for both columns or split into two distinct opaque
   labels (e.g. `resemble_proprietary_acoustic` / `resemble_proprietary_vocoder`).
4. For the Coqui Tacotron2-DDC entries currently labeled `hifigan`, check whether MLAAD actually
   used the `hifigan_v1` or `hifigan_v2` Coqui weights; v5 only stored the family.
