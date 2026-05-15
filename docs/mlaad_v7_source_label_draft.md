# MLAAD v7 Source To Acoustic/Vocoder Draft

Status: draft for human review. Do not treat low-confidence vocoder labels as final.

## Basis

- Source list comes from `mlaad_v7/scp/spoof_train.lst` + `mlaad_v7/scp/spoof_dev.lst`: 101 unique sources.
- MLAAD paper `arXiv:2401.09512` (`https://arxiv.org/pdf/2401.09512`) says v7 has 101 TTS models and 40 languages; paper metadata fields include `model name` and `architecture`.
- Paper says MLAAD fake audio is stored by language/model directory with `meta.csv`; local `MLAAD/fake/*/*/meta.csv` provides `architecture`, `training_data`, `model_name`.
- `mlaad_v5/scp/*.lst` is used as high-confidence prior for sources already present in v5.
- For source-tracing labels here, `acoustic_label` means synthesizer/acoustic architecture family; `vocoder_label` means final waveform generator/codec when identifiable.

## Open Decisions

- Many v7-era models are end-to-end or codec/LLM TTS. For these, `vocoder_label=unknown_or_integrated` until model cards/papers confirm codec/vocoder internals.
- VITS-style models keep v5 convention: `acoustic_label=vits`, `vocoder_label=hifigan`, while `vocoder2`-style integrated label can be added later if needed.
- `source` names with exact product snapshots, e.g. `Resemble.ai (April 12th, 2025)`, are preserved because protocol paths use those names.

## Source List

`Chatterbox`, `FishTTS`, `IndicF5`, `Indri-TTS-0.1`, `Llasa-1B`, `Llasa-1B-Multilingual`, `Llasa-3B`, `Llasa-8B`, `Mars5`, `MatchaTTS`, `MegaTTS3`, `MeloTTS`, `Metavoice-1B`, `Nari Dia-1.6B`, `OpenVoiceV2`, `Openaudio-S1-Mini`, `Resemble.ai (April 12th, 2025)`, `Spark-TTS-0.5B`, `Veena`, `WhisperSpeech`, `ZipVoice`, `e2-tts`, `f5-tts`, `facebook_mms-tts-deu`, `facebook_mms-tts-eng`, `facebook_mms-tts-fin`, `facebook_mms-tts-fra`, `facebook_mms-tts-hun`, `facebook_mms-tts-nld`, `facebook_mms-tts-ron`, `facebook_mms-tts-rus`, `facebook_mms-tts-swe`, `facebook_mms-tts-ukr`, `griffin_lim`, `kokoro`, `microsoft_speecht5_tts`, `optispeech`, `orpheus-tts-0.1-finetune`, `parler_tts_large_v1`, `parler_tts_mini_v0.1`, `parler_tts_mini_v1`, `sesame_csm`, `suno_bark`, `suno_bark-small`, `tts_models_bg_cv_vits`, `tts_models_bn_custom_vits-female`, `tts_models_bn_custom_vits-male`, `tts_models_cs_cv_vits`, `tts_models_da_cv_vits`, `tts_models_de_css10_vits-neon`, `tts_models_de_thorsten_tacotron2-DCA`, `tts_models_de_thorsten_tacotron2-DDC`, `tts_models_de_thorsten_vits`, `tts_models_el_cv_vits`, `tts_models_en_blizzard2013_capacitron-t2-c50`, `tts_models_en_ek1_tacotron2`, `tts_models_en_jenny_jenny`, `tts_models_en_ljspeech_fast_pitch`, `tts_models_en_ljspeech_glow-tts`, `tts_models_en_ljspeech_neural_hmm`, `tts_models_en_ljspeech_overflow`, `tts_models_en_ljspeech_speedy-speech`, `tts_models_en_ljspeech_tacotron2-DCA`, `tts_models_en_ljspeech_tacotron2-DDC`, `tts_models_en_ljspeech_tacotron2-DDC_ph`, `tts_models_en_ljspeech_vits`, `tts_models_en_ljspeech_vits--neon`, `tts_models_en_multi-dataset_tortoise-v2`, `tts_models_en_sam_tacotron-DDC`, `tts_models_es_css10_vits`, `tts_models_es_mai_tacotron2-DDC`, `tts_models_et_cv_vits`, `tts_models_fa_custom_glow-tts`, `tts_models_fi_css10_vits`, `tts_models_fr_css10_vits`, `tts_models_fr_mai_tacotron2-DDC`, `tts_models_ga_cv_vits`, `tts_models_hr_cv_vits`, `tts_models_hu_css10_vits`, `tts_models_it_mai_female_glow-tts`, `tts_models_it_mai_female_vits`, `tts_models_it_mai_male_glow-tts`, `tts_models_it_mai_male_vits`, `tts_models_lt_cv_vits`, `tts_models_lv_cv_vits`, `tts_models_mt_cv_vits`, `tts_models_multilingual_multi-dataset_bark`, `tts_models_multilingual_multi-dataset_xtts_v1.1`, `tts_models_multilingual_multi-dataset_xtts_v2`, `tts_models_pl_mai_female_vits`, `tts_models_pt_cv_vits`, `tts_models_ro_cv_vits`, `tts_models_sk_cv_vits`, `tts_models_sl_cv_vits`, `tts_models_sv_cv_vits`, `tts_models_tr_common-voice_glow-tts`, `tts_models_uk_mai_glow-tts`, `tts_models_uk_mai_vits`, `tts_models_zh-CN_baker_tacotron2-DDC-GST`, `vixTTS`, `zonosTTS-v0.1`

## Draft Mapping

| source | n | metadata architecture | acoustic label | vocoder label | confidence | basis |
|---|---:|---|---|---|---|---|
| `Chatterbox` | 894 | `Chatterbox` | `Chatterbox` | `unknown_or_integrated` | low | metadata_architecture_unverified; needs_model_card_check |
| `FishTTS` | 2711 | `FishTTS` | `FishTTS` | `unknown_or_integrated` | low | metadata_architecture_unverified; needs_model_card_check |
| `IndicF5` | 3619 | `IndicF5` | `IndicF5` | `unknown_or_integrated` | low | metadata_architecture_unverified; needs_model_card_check |
| `Indri-TTS-0.1` | 1807 | `Indri-TTS-0.1` | `Indri-TTS-0.1` | `unknown_or_integrated` | low | metadata_architecture_unverified; needs_model_card_check |
| `Llasa-1B` | 882 | `Llasa` | `Llasa` | `unknown_or_integrated` | low | metadata_architecture_unverified; needs_model_card_check |
| `Llasa-1B-Multilingual` | 8130 | `Llasa; Llasa-1B-Multilingual` | `Llasa` | `unknown_or_integrated` | low | metadata_architecture_unverified; needs_model_card_check |
| `Llasa-3B` | 926 | `Llasa` | `Llasa` | `unknown_or_integrated` | low | metadata_architecture_unverified; needs_model_card_check |
| `Llasa-8B` | 899 | `Llasa` | `Llasa` | `unknown_or_integrated` | low | metadata_architecture_unverified; needs_model_card_check |
| `Mars5` | 885 | `Mars5` | `Mars5` | `unknown` | high | from_mlaad_v5 |
| `MatchaTTS` | 898 | `MatchaTTS` | `MatchaTTS` | `hifigan` | high | from_mlaad_v5 |
| `MegaTTS3` | 1801 | `MegaTTS3` | `MegaTTS3` | `unknown_or_integrated` | low | metadata_architecture_unverified; needs_model_card_check |
| `MeloTTS` | 921 | `MeloTTS` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `Metavoice-1B` | 897 | `Metavoice-1B` | `Metavoice` | `unknown` | high | from_mlaad_v5 |
| `Nari Dia-1.6B` | 897 | `Nari Dia-1.6B` | `Nari Dia-1.6B` | `unknown_or_integrated` | low | metadata_architecture_unverified; needs_model_card_check |
| `OpenVoiceV2` | 3628 | `OpenVoiceV2` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `Openaudio-S1-Mini` | 2709 | `Openaudio-S1-Mini` | `Openaudio-S1-Mini` | `unknown_or_integrated` | low | metadata_architecture_unverified; needs_model_card_check |
| `Resemble.ai (April 12th, 2025)` | 4489 | `Resemble.ai (April 12th, 2025)` | `Resemble.ai (April 12th, 2025)` | `unknown_or_integrated` | low | metadata_architecture_unverified; needs_model_card_check |
| `Spark-TTS-0.5B` | 898 | `Spark-TTS-0.5B` | `Spark-TTS-0.5B` | `unknown_or_integrated` | low | metadata_architecture_unverified; needs_model_card_check |
| `Veena` | 1807 | `Veena` | `Veena` | `unknown_or_integrated` | low | metadata_architecture_unverified; needs_model_card_check |
| `WhisperSpeech` | 1802 | `WhisperSpeech` | `WhisperSpeech` | `vocos` | high | from_mlaad_v5 |
| `ZipVoice` | 1818 | `ZipVoice` | `ZipVoice` | `unknown_or_integrated` | low | metadata_architecture_unverified; needs_model_card_check |
| `e2-tts` | 896 | `e2-tts` | `e2-tts` | `bigvgan` | high | from_mlaad_v5 |
| `f5-tts` | 907 | `f5-tts` | `f5-tts` | `vocos` | high | from_mlaad_v5 |
| `facebook_mms-tts-deu` | 905 | `facebook/mms-tts-deu` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `facebook_mms-tts-eng` | 896 | `facebook/mms-tts-eng` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `facebook_mms-tts-fin` | 894 | `facebook/mms-tts-fin` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `facebook_mms-tts-fra` | 896 | `facebook/mms-tts-fra` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `facebook_mms-tts-hun` | 894 | `facebook/mms-tts-hun` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `facebook_mms-tts-nld` | 889 | `facebook/mms-tts-nld` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `facebook_mms-tts-ron` | 894 | `facebook/mms-tts-ron` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `facebook_mms-tts-rus` | 909 | `facebook/mms-tts-rus` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `facebook_mms-tts-swe` | 904 | `facebook/mms-tts-swe` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `facebook_mms-tts-ukr` | 896 | `facebook/mms-tts-ukr` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `griffin_lim` | 7206 | `griffin_lim` | `griffin_lim` | `none` | acoustic:low/vocoder:high | metadata_architecture_unverified; signal_processing |
| `kokoro` | 4496 | `kokoro` | `kokoro` | `unknown_or_integrated` | low | metadata_architecture_unverified; needs_model_card_check |
| `microsoft_speecht5_tts` | 892 | `microsoft/speecht5_tts` | `speecht5` | `hifigan` | high | from_mlaad_v5 |
| `optispeech` | 889 | `optispeech` | `optispeech` | `wavenext` | high | from_mlaad_v5 |
| `orpheus-tts-0.1-finetune` | 888 | `orpheus-tts-0.1-finetune` | `orpheus-tts-0.1-finetune` | `unknown_or_integrated` | low | metadata_architecture_unverified; needs_model_card_check |
| `parler_tts_large_v1` | 907 | `parler_tts_large_v1` | `parler` | `dac` | high | from_mlaad_v5 |
| `parler_tts_mini_v0.1` | 900 | `parler_tts_mini_v0.1` | `parler` | `dac` | high | from_mlaad_v5 |
| `parler_tts_mini_v1` | 909 | `parler_tts_mini_v1` | `parler` | `dac` | high | from_mlaad_v5 |
| `sesame_csm` | 916 | `sesame_csm` | `sesame_csm` | `unknown_or_integrated` | low | metadata_architecture_unverified; needs_model_card_check |
| `suno_bark` | 881 | `suno/bark` | `bark` | `bark` | high | from_mlaad_v5 |
| `suno_bark-small` | 902 | `suno/bark-small` | `bark` | `bark` | high | from_mlaad_v5 |
| `tts_models_bg_cv_vits` | 914 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_bn_custom_vits-female` | 899 | `vits-female` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_bn_custom_vits-male` | 898 | `vits-male` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_cs_cv_vits` | 897 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_da_cv_vits` | 909 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_de_css10_vits-neon` | 896 | `vits-neon` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_de_thorsten_tacotron2-DCA` | 916 | `tacotron2-DCA` | `tacotron2` | `fullband-melgan` | high | from_mlaad_v5 |
| `tts_models_de_thorsten_tacotron2-DDC` | 902 | `tacotron2-DDC` | `tacotron2` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_de_thorsten_vits` | 901 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_el_cv_vits` | 891 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_en_blizzard2013_capacitron-t2-c50` | 877 | `capacitron-t2-c50` | `tacotron2` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_en_ek1_tacotron2` | 901 | `tacotron2` | `tacotron2` | `wavegrad` | high | from_mlaad_v5 |
| `tts_models_en_jenny_jenny` | 900 | `jenny` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_fast_pitch` | 906 | `fast_pitch` | `fast_pitch` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_glow-tts` | 895 | `glow-tts` | `glow-tts` | `multi-melgan` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_neural_hmm` | 911 | `neural_hmm` | `neural_hmm` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_overflow` | 906 | `overflow` | `overflow` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_speedy-speech` | 883 | `speedy-speech` | `speedy-speech` | `melgan` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_tacotron2-DCA` | 905 | `tacotron2-DCA` | `tacotron2` | `multi-melgan` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_tacotron2-DDC` | 900 | `tacotron2-DDC` | `tacotron2` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_tacotron2-DDC_ph` | 912 | `tacotron2-DDC_ph` | `tacotron2` | `univnet` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_vits` | 908 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_en_ljspeech_vits--neon` | 904 | `vits--neon` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_en_multi-dataset_tortoise-v2` | 900 | `tortoise-v2` | `tortoise` | `univnet` | high | from_mlaad_v5 |
| `tts_models_en_sam_tacotron-DDC` | 908 | `tacotron-DDC` | `tacotron2` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_es_css10_vits` | 883 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_es_mai_tacotron2-DDC` | 899 | `tacotron2-DDC` | `tacotron2` | `fullband-melgan` | high | from_mlaad_v5 |
| `tts_models_et_cv_vits` | 902 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_fa_custom_glow-tts` | 894 | `glow-tts` | `glow-tts` | `unknown` | acoustic:medium/vocoder:low | source_name; v5_has_mixed_glow_tts_vocoders |
| `tts_models_fi_css10_vits` | 911 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_fr_css10_vits` | 893 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_fr_mai_tacotron2-DDC` | 905 | `tacotron2-DDC` | `tacotron2` | `fullband-melgan` | high | from_mlaad_v5 |
| `tts_models_ga_cv_vits` | 909 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_hr_cv_vits` | 890 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_hu_css10_vits` | 900 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_it_mai_female_glow-tts` | 911 | `glow-tts` | `glow-tts` | `unknown` | acoustic:medium/vocoder:low | source_name; v5_has_mixed_glow_tts_vocoders |
| `tts_models_it_mai_female_vits` | 904 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_it_mai_male_glow-tts` | 912 | `glow-tts` | `glow-tts` | `unknown` | acoustic:medium/vocoder:low | source_name; v5_has_mixed_glow_tts_vocoders |
| `tts_models_it_mai_male_vits` | 904 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_lt_cv_vits` | 909 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_lv_cv_vits` | 888 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_mt_cv_vits` | 912 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_multilingual_multi-dataset_bark` | 28839 | `bark` | `bark` | `bark` | high | from_mlaad_v5 |
| `tts_models_multilingual_multi-dataset_xtts_v1.1` | 12600 | `xtts_v1.1` | `xtts_v1.1` | `univnet` | high | from_mlaad_v5 |
| `tts_models_multilingual_multi-dataset_xtts_v2` | 15353 | `xtts_v2` | `xtts_v2` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_pl_mai_female_vits` | 909 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_pt_cv_vits` | 895 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_ro_cv_vits` | 899 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_sk_cv_vits` | 903 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_sl_cv_vits` | 897 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_sv_cv_vits` | 902 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_tr_common-voice_glow-tts` | 898 | `glow-tts` | `glow-tts` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_uk_mai_glow-tts` | 895 | `glow-tts` | `glow-tts` | `multi-melgan` | high | from_mlaad_v5 |
| `tts_models_uk_mai_vits` | 893 | `vits` | `vits` | `hifigan` | high | from_mlaad_v5 |
| `tts_models_zh-CN_baker_tacotron2-DDC-GST` | 895 | `tacotron2-DDC-GST` | `tacotron2` | `hifigan` | acoustic:medium/vocoder:low | source_name; default_tacotron2_guess |
| `vixTTS` | 1798 | `vixTTS` | `xtts_v2` | `hifigan` | high | from_mlaad_v5 |
| `zonosTTS-v0.1` | 1793 | `zonosTTS-v0.1` | `zonosTTS-v0.1` | `unknown_or_integrated` | low | metadata_architecture_unverified; needs_model_card_check |

## High-Confidence Labels From MLAAD v5

| source | acoustic | vocoder | v5 vocoder2 |
|---|---|---|---|
| `Mars5` | `Mars5` | `unknown` | `encodec` |
| `MatchaTTS` | `MatchaTTS` | `hifigan` | `hifigan` |
| `MeloTTS` | `vits` | `hifigan` | `vits` |
| `Metavoice-1B` | `Metavoice` | `unknown` | `encodec` |
| `OpenVoiceV2` | `vits` | `hifigan` | `vits` |
| `WhisperSpeech` | `WhisperSpeech` | `vocos` | `encodec` |
| `e2-tts` | `e2-tts` | `bigvgan` | `bigvgan` |
| `f5-tts` | `f5-tts` | `vocos` | `vocos` |
| `facebook_mms-tts-deu` | `vits` | `hifigan` | `vits` |
| `facebook_mms-tts-eng` | `vits` | `hifigan` | `vits` |
| `facebook_mms-tts-fin` | `vits` | `hifigan` | `vits` |
| `facebook_mms-tts-fra` | `vits` | `hifigan` | `vits` |
| `facebook_mms-tts-hun` | `vits` | `hifigan` | `vits` |
| `facebook_mms-tts-nld` | `vits` | `hifigan` | `vits` |
| `facebook_mms-tts-ron` | `vits` | `hifigan` | `vits` |
| `facebook_mms-tts-rus` | `vits` | `hifigan` | `vits` |
| `facebook_mms-tts-swe` | `vits` | `hifigan` | `vits` |
| `facebook_mms-tts-ukr` | `vits` | `hifigan` | `vits` |
| `microsoft_speecht5_tts` | `speecht5` | `hifigan` | `hifigan` |
| `optispeech` | `optispeech` | `wavenext` | `optispeech` |
| `parler_tts_large_v1` | `parler` | `dac` | `dac` |
| `parler_tts_mini_v0.1` | `parler` | `dac` | `dac` |
| `parler_tts_mini_v1` | `parler` | `dac` | `dac` |
| `suno_bark` | `bark` | `bark` | `bark` |
| `suno_bark-small` | `bark` | `bark` | `bark` |
| `tts_models_bg_cv_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_bn_custom_vits-female` | `vits` | `hifigan` | `vits` |
| `tts_models_bn_custom_vits-male` | `vits` | `hifigan` | `vits` |
| `tts_models_cs_cv_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_da_cv_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_de_css10_vits-neon` | `vits` | `hifigan` | `vits` |
| `tts_models_de_thorsten_tacotron2-DCA` | `tacotron2` | `fullband-melgan` | `fullband-melgan` |
| `tts_models_de_thorsten_tacotron2-DDC` | `tacotron2` | `hifigan` | `hifigan` |
| `tts_models_de_thorsten_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_el_cv_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_en_blizzard2013_capacitron-t2-c50` | `tacotron2` | `hifigan` | `hifigan` |
| `tts_models_en_ek1_tacotron2` | `tacotron2` | `wavegrad` | `wavegrad` |
| `tts_models_en_jenny_jenny` | `vits` | `hifigan` | `vits` |
| `tts_models_en_ljspeech_fast_pitch` | `fast_pitch` | `hifigan` | `hifigan` |
| `tts_models_en_ljspeech_glow-tts` | `glow-tts` | `multi-melgan` | `multi-melgan` |
| `tts_models_en_ljspeech_neural_hmm` | `neural_hmm` | `hifigan` | `hifigan` |
| `tts_models_en_ljspeech_overflow` | `overflow` | `hifigan` | `hifigan` |
| `tts_models_en_ljspeech_speedy-speech` | `speedy-speech` | `melgan` | `melgan` |
| `tts_models_en_ljspeech_tacotron2-DCA` | `tacotron2` | `multi-melgan` | `multi-melgan` |
| `tts_models_en_ljspeech_tacotron2-DDC` | `tacotron2` | `hifigan` | `hifigan` |
| `tts_models_en_ljspeech_tacotron2-DDC_ph` | `tacotron2` | `univnet` | `univnet` |
| `tts_models_en_ljspeech_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_en_ljspeech_vits--neon` | `vits` | `hifigan` | `vits` |
| `tts_models_en_multi-dataset_tortoise-v2` | `tortoise` | `univnet` | `tortoise` |
| `tts_models_en_sam_tacotron-DDC` | `tacotron2` | `hifigan` | `hifigan` |
| `tts_models_es_css10_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_es_mai_tacotron2-DDC` | `tacotron2` | `fullband-melgan` | `fullband-melgan` |
| `tts_models_et_cv_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_fi_css10_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_fr_css10_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_fr_mai_tacotron2-DDC` | `tacotron2` | `fullband-melgan` | `fullband-melgan` |
| `tts_models_ga_cv_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_hr_cv_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_hu_css10_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_it_mai_female_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_it_mai_male_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_lt_cv_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_lv_cv_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_mt_cv_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_multilingual_multi-dataset_bark` | `bark` | `bark` | `bark` |
| `tts_models_multilingual_multi-dataset_xtts_v1.1` | `xtts_v1.1` | `univnet` | `univnet` |
| `tts_models_multilingual_multi-dataset_xtts_v2` | `xtts_v2` | `hifigan` | `xtts_v2` |
| `tts_models_pl_mai_female_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_pt_cv_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_ro_cv_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_sk_cv_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_sl_cv_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_sv_cv_vits` | `vits` | `hifigan` | `vits` |
| `tts_models_tr_common-voice_glow-tts` | `glow-tts` | `hifigan` | `hifigan` |
| `tts_models_uk_mai_glow-tts` | `glow-tts` | `multi-melgan` | `multi-melgan` |
| `tts_models_uk_mai_vits` | `vits` | `hifigan` | `vits` |
| `vixTTS` | `xtts_v2` | `hifigan` | `xtts_v2` |

## Needs Manual Verification First

- `Chatterbox`: acoustic=`Chatterbox`, vocoder=`unknown_or_integrated`, basis=metadata_architecture_unverified; needs_model_card_check.
- `FishTTS`: acoustic=`FishTTS`, vocoder=`unknown_or_integrated`, basis=metadata_architecture_unverified; needs_model_card_check.
- `IndicF5`: acoustic=`IndicF5`, vocoder=`unknown_or_integrated`, basis=metadata_architecture_unverified; needs_model_card_check.
- `Indri-TTS-0.1`: acoustic=`Indri-TTS-0.1`, vocoder=`unknown_or_integrated`, basis=metadata_architecture_unverified; needs_model_card_check.
- `Llasa-1B`: acoustic=`Llasa`, vocoder=`unknown_or_integrated`, basis=metadata_architecture_unverified; needs_model_card_check.
- `Llasa-1B-Multilingual`: acoustic=`Llasa`, vocoder=`unknown_or_integrated`, basis=metadata_architecture_unverified; needs_model_card_check.
- `Llasa-3B`: acoustic=`Llasa`, vocoder=`unknown_or_integrated`, basis=metadata_architecture_unverified; needs_model_card_check.
- `Llasa-8B`: acoustic=`Llasa`, vocoder=`unknown_or_integrated`, basis=metadata_architecture_unverified; needs_model_card_check.
- `MegaTTS3`: acoustic=`MegaTTS3`, vocoder=`unknown_or_integrated`, basis=metadata_architecture_unverified; needs_model_card_check.
- `Nari Dia-1.6B`: acoustic=`Nari Dia-1.6B`, vocoder=`unknown_or_integrated`, basis=metadata_architecture_unverified; needs_model_card_check.
- `Openaudio-S1-Mini`: acoustic=`Openaudio-S1-Mini`, vocoder=`unknown_or_integrated`, basis=metadata_architecture_unverified; needs_model_card_check.
- `Resemble.ai (April 12th, 2025)`: acoustic=`Resemble.ai (April 12th, 2025)`, vocoder=`unknown_or_integrated`, basis=metadata_architecture_unverified; needs_model_card_check.
- `Spark-TTS-0.5B`: acoustic=`Spark-TTS-0.5B`, vocoder=`unknown_or_integrated`, basis=metadata_architecture_unverified; needs_model_card_check.
- `Veena`: acoustic=`Veena`, vocoder=`unknown_or_integrated`, basis=metadata_architecture_unverified; needs_model_card_check.
- `ZipVoice`: acoustic=`ZipVoice`, vocoder=`unknown_or_integrated`, basis=metadata_architecture_unverified; needs_model_card_check.
- `griffin_lim`: acoustic=`griffin_lim`, vocoder=`none`, basis=metadata_architecture_unverified; signal_processing.
- `kokoro`: acoustic=`kokoro`, vocoder=`unknown_or_integrated`, basis=metadata_architecture_unverified; needs_model_card_check.
- `orpheus-tts-0.1-finetune`: acoustic=`orpheus-tts-0.1-finetune`, vocoder=`unknown_or_integrated`, basis=metadata_architecture_unverified; needs_model_card_check.
- `sesame_csm`: acoustic=`sesame_csm`, vocoder=`unknown_or_integrated`, basis=metadata_architecture_unverified; needs_model_card_check.
- `tts_models_fa_custom_glow-tts`: acoustic=`glow-tts`, vocoder=`unknown`, basis=source_name; v5_has_mixed_glow_tts_vocoders.
- `tts_models_it_mai_female_glow-tts`: acoustic=`glow-tts`, vocoder=`unknown`, basis=source_name; v5_has_mixed_glow_tts_vocoders.
- `tts_models_it_mai_male_glow-tts`: acoustic=`glow-tts`, vocoder=`unknown`, basis=source_name; v5_has_mixed_glow_tts_vocoders.
- `tts_models_zh-CN_baker_tacotron2-DDC-GST`: acoustic=`tacotron2`, vocoder=`hifigan`, basis=source_name; default_tacotron2_guess.
- `zonosTTS-v0.1`: acoustic=`zonosTTS-v0.1`, vocoder=`unknown_or_integrated`, basis=metadata_architecture_unverified; needs_model_card_check.
