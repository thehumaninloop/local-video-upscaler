# Local AI Video Upscaler (`360p` → `1080p` / `2K` / `4K`)

Batch-upscale folders of low-resolution AI video drafts (`360p` / `640x360`) into crisp **1080p**, **2K**, or **4K** MP4 files locally on your Mac (Apple Silicon GPU via Vulkan/MoltenVK) or Linux machine—with no cloud queues or per-clip upscaling fees.

Built and documented in public on [@emmawithhuman](https://www.youtube.com/@emmawithhuman).

---

## Why Generate at `360p` First?

* Drafting clips at `360p` (`640x360`) typically uses **1/3 of the generation credits** compared to `720p`, letting you test about **3x more takes** on the same monthly plan.
* Once you select your winning clips, `upscale.sh` scales them locally using clean integer math:
  * **Default (`1080p`):** `640x360` × `3` (`realesr-animevideov3 -s 3`) = exact `1920x1080` Full HD (`_1080p.mp4`)
  * **`--2k`:** `640x360` × `4` (`-s 4`) = exact `2560x1440` 2K QHD (`_2k.mp4`)
  * **`--4k`:** `640x360` × `4` + `FFmpeg` Lanczos pass = `3840x2160` 4K UHD (`_4k.mp4`)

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
```

---

## 1. Setup & Installation

### Step 1: Clone the repository

```bash
git clone https://github.com/thehumaninloop/local-video-upscaler.git
cd local-video-upscaler
```

### Step 2: Install `FFmpeg` (includes `ffprobe`)

* **macOS (Homebrew):**

  ```bash
  brew install ffmpeg
  ```
* **Ubuntu / Debian:**

  ```bash
  sudo apt update && sudo apt install -y ffmpeg
  ```

### Step 3: Install the official `Real-ESRGAN-ncnn-vulkan` binary

#### Option A: Automatic Setup (Recommended)

Run the included setup script to download the official `v0.2.0` release from `xinntao/Real-ESRGAN-ncnn-vulkan` over HTTPS, unpack it into `tools/realesrgan/`, set executable permissions, and clear the macOS quarantine flag:

```bash
chmod +x scripts/setup.sh
./scripts/setup.sh
```

#### Option B: Manual Setup

If you prefer to download and inspect the files yourself:

1. Download `realesrgan-ncnn-vulkan-v0.2.0-macos.zip` (or the Ubuntu/Windows build) directly from the official GitHub Releases page:\
   https://github.com/xinntao/Real-ESRGAN-ncnn-vulkan/releases
2. Extract the archive so `realesrgan-ncnn-vulkan` and the `models/` folder live inside `tools/realesrgan/`.
3. Make both scripts executable:

   ```bash
   chmod +x scripts/upscale.sh tools/realesrgan/realesrgan-ncnn-vulkan
   ```
4. **macOS Gatekeeper Note:** If macOS blocks the unsigned binary on first run, clear the quarantine attribute or allow it in **System Settings → Privacy & Security**:

   ```bash
   xattr -dr com.apple.quarantine tools/realesrgan/
   ```

> **Note:** For security and repository size, compiled binaries and model weights are **not** bundled in this repository and are excluded via `.gitignore`.

---

## 2. Usage

Place your `.mp4` clips in any folder (for example `clips/`), then run `scripts/upscale.sh` pointing at that folder:

```bash
# Default: Upscale all .mp4 files in clips/ to 1080p (1920x1080)
./scripts/upscale.sh clips

# Upscale to 2K (2560x1440)
./scripts/upscale.sh clips --2k

# Upscale to 4K (3840x2160)
./scripts/upscale.sh clips --4k
```

### Folder Caching (`.last_folder`)

The script remembers the last folder you passed in `.last_folder`. On subsequent runs, you can omit the folder path:

```bash
./scripts/upscale.sh --4k
```

### Output

* Upscaled videos are saved inside `<your-folder>/upscaled/` with `_1080p.mp4`, `_2k.mp4`, or `_4k.mp4` suffixes.
* Original frame rate is locked via `ffprobe`, audio streams are copied untouched (`-c:a copy`), and video is encoded with `libx264 -crf 16 -pix_fmt yuv420p` for clean editing in DaVinci Resolve or CapCut.
* Temporary extracted PNG frames are cleaned up automatically after each clip (including if you stop the script with `Ctrl+C`).

---

## 3. Troubleshooting

* **`Error: ffmpeg is not installed`** — Install `FFmpeg` (see Step 2) and make sure it is available on your `PATH`.
* **`Error: tools/realesrgan/realesrgan-ncnn-vulkan not found or not executable`** — Run `./scripts/setup.sh` or complete the manual setup in Step 3.
* **Permission denied when running `./scripts/upscale.sh`** — Run `chmod +x scripts/upscale.sh`.
* **macOS says the developer cannot be verified** — Run `xattr -dr com.apple.quarantine tools/realesrgan/` or allow the binary under **System Settings → Privacy & Security**.
* **Using `upscale.py` instead of `upscale.sh`?** — Make sure the file inside `scripts/` is renamed to `upscale.sh` if it contains the Bash script.

---

## License

* The wrapper scripts (`scripts/upscale.sh` and `scripts/setup.sh`) are released under the **MIT License**.
* `Real-ESRGAN-ncnn-vulkan` and its pre-trained models belong to their original authors (`xinntao/Real-ESRGAN-ncnn-vulkan`, MIT License) and are downloaded directly from the upstream releases page rather than redistributed here.
