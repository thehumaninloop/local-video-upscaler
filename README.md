# Local AI Video Upscaler (`360p` → `1080p` / `2K` / `4K`)

Batch-upscale folders of low-resolution AI video drafts (`360p` / `640x360`) into crisp **1080p**, **2K**, or **4K** MP4 files locally on your Mac (Apple Silicon GPU via Vulkan/MoltenVK) or Linux machine—with no cloud queues or per-clip upscaling fees.

Built and documented in public on [@emmawithhuman](https://www.youtube.com/@emmawithhuman).

---

## Why Generate at `360p` First?
- Drafting clips at `360p` (`640x360`) typically uses **1/3 of the generation credits** compared to `720p`, letting you test about **3x more takes** on the same monthly plan.
- Once you select your winning clips, `upscale.sh` scales them locally using clean integer math:
  - **Default (`1080p`):** `640x360` × `3` (`realesr-animevideov3 -s 3`) = exact `1920x1080` Full HD (`_1080p.mp4`)
  - **`--2k`:** `640x360` × `4` (`-s 4`) = exact `2560x1440` 2K QHD (`_2k.mp4`)
  - **`--4k`:** `640x360` × `4` + `FFmpeg` Lanczos pass = `3840x2160` 4K UHD (`_4k.mp4`)

---

## Repository Structure

```text
local-video-upscaler/
├── .gitignore              # Keeps downloaded binaries and video outputs out of Git
├── README.md
├── scripts/
│   ├── setup.sh            # One-command installer for the official Real-ESRGAN binary
│   └── upscale.sh          # Batch video upscaling script
└── tools/
    └── realesrgan/         # (Created by setup.sh — ignored by Git)
        ├── realesrgan-ncnn-vulkan
        └── models/
