# Speech & Audio AI Research Vocabulary Reference (On-Demand)

Consult this lexicon **only** when `/reframe` Track A handles speech synthesis
(TTS), speech recognition (ASR), neural audio codecs, voice cloning, speaker
diarization, or real-time conversational voice agents. Pick only terms grounded
in the user's audio pipeline and symptom.

## 1. Acoustic Representation & Neural Audio Codecs（聲學表徵與神經音訊編解碼）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Neural audio codec (EnCodec / DAC / Mimi)` | 神經音訊編解碼器 | Raw waveform modeling is too slow for LLM-style speech generation -> compress audio into discrete token frames at low frame rate (e.g., 12.5-50 Hz). |
| `Residual Vector Quantization (RVQ)` | 殘差向量量化 | Single codebook drops fine audio detail or timbre -> stack coarse-to-fine quantizer layers and inspect bitrate vs. reconstruction fidelity. |
| `Semantic vs. Acoustic tokens` | 語意與聲學權杖分離 | Speech LM captures pronunciation yet loses speaker voice, or vice versa -> decouple phonetic/semantic tokens from fine acoustic/timbre tokens. |
| `Mel-spectrogram` | 梅爾頻譜圖 | Need an interpretable mid-level time-frequency target for TTS/ASR -> tune FFT window, hop length, and mel bins matched to the target sample rate. |
| `Neural vocoder (HiFi-GAN / BigVGAN / Vocos)` | 神經聲碼器 | Reconstructed speech sounds metallic, buzzy, or phase-smeared -> benchmark vocoder phase reconstruction and high-frequency aliasing artifacts. |
| `F0 / Pitch contour` | 基頻與音高輪廓 | Mandarin tones or question intonations sound flat or wrong -> track and condition explicitly on pitch contour and voiced/unvoiced flags. |
| `Prosody (Stress, Rhythm, Pause)` | 韻律與停連節奏 | Synthetic speech pronounces words right yet sounds robotic -> model speaking rate, emphasis, breathing, and clause-boundary pause durations. |
| `Formants & Timbre` | 共振峰與音色特徵 | Cloned voice matches pitch yet sounds like a different person -> inspect spectral envelope fidelity and speaker embedding similarity. |
| `Speaker embedding (d-vector / ECAPA-TDNN)` | 說話者向量表徵 | Multi-speaker TTS bleeds one speaker's voice into another -> extract robust speaker embeddings and measure cosine similarity on held-out utterances. |

## 2. Text-to-Speech & Voice Cloning（語音合成與聲音複製）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Zero-shot voice cloning` | 零樣本聲音複製 | Need to match a speaker's voice from a 3-10 second reference clip without fine-tuning -> use in-context acoustic prompting or speaker-conditioned flow/codec TTS. |
| `Flow-matching / Diffusion TTS` | 流匹配與擴散語音合成 | Autoregressive TTS occasionally skips words or loops endlessly -> compare non-autoregressive flow matching (e.g., F5-TTS / Matcha) for speed and stability. |
| `Autoregressive codec LM` | 自回歸語音語言模型 | Need expressive laughter, hesitations, and natural conversational prosody -> model discrete audio tokens autoregressively with repetition-penalty guards. |
| `Duration modeling & Forced alignment` | 時長預測與強制對齊 | Speech rushes syllables or misaligns subtitles with audio -> align text-to-phoneme timestamps using MFA/CTC forced alignment. |
| `G2P (Grapheme-to-Phoneme) & Polyphone disambiguation` | 字素轉音素與多音字消歧 | TTS misreads Chinese polyphones (e.g., 銀行/行走), numbers, or brand acronyms -> audit text normalization and contextual G2P front-end before blaming the acoustic model. |
| `Prompt leakage / Reference bleed` | 參考音訊殘留與洩漏 | Cloned audio repeats words or background noise from the reference prompt -> trim silence cleanly, denoise reference clip, and isolate prompt tokens. |
| `Streaming TTS & Time-to-First-Audio (TTFA)` | 串流語音合成與首包延遲 | Voice agent waits for the entire sentence to finish synthesizing before speaking -> chunk synthesis at clause boundaries and optimize TTFA below 300 ms. |

## 3. Speech Recognition & Speaker Understanding（語音辨識與說話者分析）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `CTC vs. RNN-T vs. Encoder-Decoder (Whisper)` | 辨識架構選型 | Offline accuracy is high yet real-time streaming lags or cuts words -> pick streaming-native RNN-T/CTC for live captions vs. encoder-decoder for offline batch. |
| `WER / CER (Word / Character Error Rate)` | 詞錯誤率與字錯誤率 | "ASR feels inaccurate" lacks a measurable baseline -> track CER for Chinese/CJK, WER for English, and separate substitution/deletion/insertion errors. |
| `Code-switching` | 跨語碼轉換（中英夾雜） | ASR/TTS breaks whenever Taiwanese Mandarin mixes English tech terms -> evaluate on explicit Mandarin-English code-switched test sets and tune tokenizer/G2P. |
| `ASR hallucination / Repetition loops` | 辨識幻覺與重複鬼打牆 | Whisper outputs fake subtitles ("Thanks for watching") during silence -> gate ASR behind VAD and apply compression-ratio / no-speech-prob thresholds. |
| `Hotword / Contextual biasing` | 熱詞與領域專詞偏置 | ASR keeps misspelling domain jargon or proper nouns -> inject shallow-fusion biasing lists or contextual prompts and measure entity recall. |
| `Speaker diarization` | 說話者分離與分段標記 | Meeting transcript merges two speakers into one speaker label -> combine VAD, speaker embeddings, clustering, and overlap-aware diarization (DER metric). |
| `Speech enhancement & Dereverberation` | 語音增強與去殘響 | Far-field mic or café noise wrecks downstream ASR/cloning -> front-load denoising/dereverberation and verify it does not introduce artifacts that hurt ASR. |

## 4. Real-Time Conversational & Full-Duplex Speech（即時對話與全雙工語音）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `VAD (Voice Activity Detection)` | 語音活動偵測 | System transcribes keyboard clicks or clips the first syllable of speech -> tune Silero/neural VAD thresholds with pre-speech padding ring buffers. |
| `Endpointing / End-of-Turn (EOT) detection` | 回合結束偵測 | Bot either cuts the user off mid-pause or waits awkwardly 2 seconds after they finish -> combine acoustic silence with semantic end-of-turn prediction. |
| `Barge-in & Full-duplex speech` | 插話打斷與全雙工對話 | User cannot interrupt the AI while it is speaking -> cancel in-flight TTS playback immediately on user speech and roll back unspoken assistant context. |
| `AEC (Acoustic Echo Cancellation)` | 聲學回音消除 | Voice bot hears its own speaker output and interrupts itself -> enforce browser/hardware AEC before VAD triggers barge-in. |
| `Backchanneling` | 附和回饋音 | Conversational AI feels stiff while listening to a long user story -> model subtle non-interruptive listening cues sparingly without hijacking the turn. |
| `Speech-to-Speech (S2S) vs. Cascaded pipeline` | 原生語音對語音與串接管線 | Cascaded ASR->LLM->TTS loses tone/emotion and stacks latency -> benchmark native S2S against cascaded pipelines on latency, emotion retention, and tool-call accuracy. |

## 5. Audio Evaluation Metrics（語音品質與評測指標）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `MOS / CMOS & MUSHRA` | 主觀聽感評分與盲測 | Automated metrics look good while human listeners hate the voice -> run blind comparative listening tests (CMOS/MUSHRA) on diverse real prompts. |
| `UTMOS / DNSMOS / PESQ / STOI` | 自動語音品質與清晰度指標 | Cannot run human panels on every training checkpoint -> track neural MOS predictors (UTMOS/DNSMOS) plus intelligibility (ASR round-trip CER) per checkpoint. |
| `Speaker similarity (SIM-o / SIM-r)` | 說話者音色相似度 | Unsure if cloning improved without losing pronunciation -> report speaker embedding similarity jointly with round-trip WER/CER so neither axis cheats. |
| `LUFS & True Peak loudness normalization` | 響度標準化與真峰值控制 | Audio clips jump in volume across lessons or speakers -> normalize output loudness to target LUFS (e.g., -14 to -16 LUFS) with true-peak ceiling. |
