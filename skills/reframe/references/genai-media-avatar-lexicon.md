# AI Image, Video Generation & Digital Humans Vocabulary Reference (On-Demand)

Consult this lexicon **only** when `/reframe` Track A handles generative image
workflows, AI video synthesis, cinematography prompts, or digital humans /
talking-head avatars. Pick only terms grounded in the user's pipeline and
symptom.

## 1. AI Image Generation: Lighting, Optics & Composition（AI 繪圖：光影、鏡頭與構圖）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Focal length & Compression` | 焦距與空間壓縮感 | Portraits look weirdly distorted or backgrounds feel flat -> specify lens optics (e.g., 85mm telephoto compression vs. 24mm wide-angle perspective). |
| `Depth of field & Bokeh` | 景深與散景虛化 | Subject blends into busy clutter or blur looks artificial -> specify aperture depth of field, focus plane, and natural bokeh falloff. |
| `Chiaroscuro / Key-to-fill ratio` | 明暗對照與主輔光比 | Image looks flat and overly evenly lit like generic AI art -> define directional key light, shadow contrast ratio, and negative fill. |
| `Rim lighting / Backlight separation` | 輪廓光與背光分離 | Dark hair or clothing merges into a dark background -> add crisp rim lighting to separate subject silhouette from background plane. |
| `Subsurface scattering (SSS)` | 次表面散射 | Skin, wax, or foliage looks like opaque plastic -> call out realistic light transmission and warm subsurface scattering on skin/ears. |
| `Color grading & Gamut harmony` | 調色分級與色域協調 | Colors look oversaturated and garish -> specify a restrained palette, film stock color response, and highlight roll-off. |
| `Rule of thirds & Negative space` | 三分法與留白負空間 | Subject sits awkwardly dead-center with no room for typography -> compose with intentional asymmetric balance and clean negative space. |
| `Leading lines & Framing` | 引導線與框中框構圖 | Viewer's eye wanders across a busy scene -> use architectural or lighting leading lines to direct focus straight to the focal subject. |

## 2. Generative Image Pipeline & Control（繪圖生成管線與精準控制）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `CFG / Guidance scale` | 引導權重強度 | Outputs either ignore the prompt or look fried/over-cooked -> sweep CFG scale to balance prompt adherence against artifacting. |
| `Flow matching vs. Diffusion sampling` | 流匹配與擴散取樣器 | Generation takes too many steps or smears fine detail -> match scheduler/sampler and step count to the model's training objective. |
| `Denoising strength` | 去噪重繪強度 | Image-to-image either barely edits or destroys original layout -> tune denoising strength explicitly (0.25-0.45 polish vs. 0.65+ structural change). |
| `ControlNet conditioning` | ControlNet 結構條件控制 | Text prompts alone cannot lock exact pose, room layout, or edges -> condition generation on Canny, Depth, OpenPose, or Lineart maps. |
| `IP-Adapter / Reference conditioning` | 參考圖特徵注入 | Multi-shot series drifts in art style or character wardrobe -> inject image embeddings via IP-Adapter or native reference-image slots. |
| `LoRA rank & Trigger weight` | LoRA 秩與權重平衡 | Custom style or character LoRA overfits background or breaks hands -> adjust LoRA strength, rank, or block-wise weights. |
| `Inpainting / Outpainting mask feathering` | 局部重繪與延展羽化 | Edited patch leaves a visible square seam or color shift -> feather mask boundaries and run differential diffusion / color-matched blending. |
| `Latent upscaling vs. Pixel tiled upscaling` | 潛空間與分塊像素放大 | High-res render repeats limbs or softens textures -> generate at native aspect bucket, then apply tiled ControlNet Tile upscaling. |
| `Seed determinism & Prompt adherence` | 隨機種子重現與提示詞遵循 | Changing one adjective alters the whole composition -> fix seed and isolate one variable at a time when A/B testing prompts. |

## 3. AI Video Generation & Cinematography（AI 影片生成與運鏡語法）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Temporal consistency` | 時間軸一致性 | Textures, clothes, or background props flicker and mutate frame to frame -> constrain motion magnitude, use first/last keyframes, or temporal attention locks. |
| `Identity preservation` | 角色身份一致性 | Character's face turns into someone else after turning their head -> anchor multi-angle character sheets and identity-conditioned video models. |
| `Camera grammar (Dolly, Tracking, Whip pan, Rack focus)` | 運鏡語法 | Saying "cool camera movement" creates chaotic drifting -> specify exact single camera move (slow push-in dolly, locked tripod, lateral tracking, rack focus). |
| `Keyframe interpolation (First/Last frame)` | 首尾關鍵影格補間 | Free text-to-video wanders off-script halfway through -> generate clean start and end frames first, then constrain video synthesis between them. |
| `Motion brush / Trajectory control` | 動態筆刷與軌跡控制 | Wrong parts of the scene move while the subject stays frozen -> mask static vs. moving regions and supply explicit motion vectors. |
| `Optical flow & Motion blur` | 光流與動態模糊 | Fast motion looks stuttery or melts into smear -> evaluate optical flow smoothness and enforce physically plausible shutter motion blur. |
| `Blocking & Continuity editing` | 角色調度與連戲剪輯 | Multi-shot AI clips feel stitched together awkwardly -> preserve 180-degree eyeline rule, screen direction, and matching lighting across cuts. |
| `Shot-reverse-shot & Match cut` | 正反打與匹配剪輯 | Dialogue or transitions feel jarring -> plan shot list with consistent focal length, eye-line height, and visual match-cut anchors. |
| `Physics plausibility / Morphing artifacts` | 物理合理性與變形偽影 | Hands gain extra fingers, liquids defy gravity, or objects melt -> simplify concurrent interactions per shot and verify against failure-mode checklist. |

## 4. Digital Humans & Neural Avatars（數位人與神經化身）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Viseme & Lip-sync accuracy` | 視位與唇形同步精度 | Mouth moves vaguely open/close without matching syllables -> drive mouth shapes from phoneme-to-viseme alignment and verify sync offset (LSE-C / LSE-D). |
| `Blendshapes (ARKit 52)` | 混合變形表情權重 | Avatar face looks stiff or melts during smiles -> drive expressions via standardized ARKit 52 blendshape coefficients with clamped physiological ranges. |
| `FACS (Facial Action Coding System)` | 臉部動作編碼系統 | Emotional expressions look fake (e.g., mouth smiles while eyes stay dead) -> coordinate Action Units (e.g., AU6 cheek raiser + AU12 lip corner puller). |
| `Gaze redirection & Micro-saccades` | 視線校正與微眼跳 | Avatar stares dead-eyed at the lens -> add subtle blinking, eye-contact lock, and natural micro-saccades during speech pauses. |
| `Micro-expressions & Head pose dynamics` | 微表情與頭部律動 | Talking head looks glued to a tripod -> couple speech prosody/emphasis with natural head nods, eyebrow lifts, and upper-torso breathing. |
| `Uncanny valley` | 恐怖谷效應 | Photoreal avatar feels creepy due to tiny eye/skin/timing flaws -> either fix timing/eye-wetness/teeth artifacts rigorously or step slightly toward stylized realism. |
| `3D Gaussian Splatting (3DGS) avatar` | 3D 高斯潑濺數位人 | 2D warping avatars break when turning sideways, while NeRF is too slow for real-time -> evaluate animatable 3DGS avatars for real-time multi-view rendering. |
| `Neural relighting & Compositing` | 神經重打光與合成匹配 | Digital human looks pasted onto a virtual studio background -> match environment lighting probes, edge spill, and specular eye reflections. |
| `Rigging, Skinning & Motion retargeting` | 骨架綁定、蒙皮與動作重定向 | Captured actor movement twists avatar shoulders or wrists unnaturally -> enforce joint constraints and clean skeleton retargeting weights. |
| `Audio-driven facial animation` | 音訊驅動臉部動畫 | Lip-sync works only for English and breaks on Mandarin tones or pauses -> test target-language phoneme alignment and co-articulation smoothing. |
| `Streaming turn-taking latency` | 即時對話回合延遲 | Interactive digital human freezes for 3 seconds before replying -> measure end-to-end ASR + LLM + TTS + avatar render latency and add listening idle states. |
