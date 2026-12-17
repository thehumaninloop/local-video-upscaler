# Local AI Video Upscaler (`360p` → `1080p` / `2K` / `4K`)

Batch-upscale folders of low-res AI video drafts (`360p` / `640x360`) into crisp **1080p**, **2K**, or **4K** MP4 files locally on your Mac (Apple Silicon GPU via Vulkan/MoltenVK) or Linux machine—with zero cloud queues or per-clip upscaling fees.

Built and documented in public on [@emmawithhuman](https://www.youtube.com/@emmawithhuman).

---

## Why Generate at `360p` First?
- Drafting clips at `360p` (`640x360`) uses **1/3 of the generation credits** compared to `720p`, giving you **3x more takes** per month.
- Once you pick your winning clips, this script scales them locally using clean integer math:
  - **Default (`1080p`):** `640x360` × `3` (`realesr-animevideov3 -s 3`) = exact `1920x1080` Full HD
  - **`--2k`:** `640x360` × `4` (`-s 4`) = exact `2560x1440` 2K QHD
  - **`--4k`:** `640x360` × `4` + `FFmpeg` Lanczos pass = `3840x2160` 4K UHD

---

## 1. Prerequisites

1. **Install `FFmpeg` (includes `ffprobe`):**
   ```bash
   brew install ffmpeg
   
## Usage
# Default: Upscale to 1080p
./scripts/upscale.sh clips

# Upscale to 2K (2560x1440)
./scripts/upscale.sh clips --2k

# Upscale to 4K (3840x2160)
./scripts/upscale.sh clips --4k
