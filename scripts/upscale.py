#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$REPO_ROOT"

UPSCALER="$REPO_ROOT/tools/realesrgan/realesrgan-ncnn-vulkan"
MODELS_DIR="$REPO_ROOT/tools/realesrgan/models"
CACHE_FILE="$REPO_ROOT/.last_folder"

MODE="1080p"
INPUT_DIR=""

for arg in "$@"; do
  case "$arg" in
    --2k)
      MODE="2k"
      ;;
    --4k)
      MODE="4k"
      ;;
    --*)
      echo "Unknown option: $arg"
      echo "Usage: ./scripts/upscale.sh <path-to-videos-folder> [--2k | --4k]"
      exit 1
      ;;
    *)
      INPUT_DIR="$arg"
      ;;
  esac
done

if [ -z "$INPUT_DIR" ]; then
  if [ -f "$CACHE_FILE" ]; then
    INPUT_DIR=$(tr -d '\r\n' < "$CACHE_FILE")
    echo "Using locked folder: $INPUT_DIR"
  else
    echo "Usage: ./scripts/upscale.sh <path-to-videos-folder> [--2k | --4k]"
    exit 1
  fi
else
  echo "$INPUT_DIR" > "$CACHE_FILE"
  echo "Locked folder: $INPUT_DIR"
fi

# Verify dependencies
for cmd in ffmpeg ffprobe; do
  if ! command -v "$cmd" >/dev/null 2>&1; then
    echo "Error: $cmd is not installed. Install it first (e.g., brew install ffmpeg)."
    exit 1
  fi
done

if [ ! -x "$UPSCALER" ]; then
  echo "Error: $UPSCALER not found or not executable."
  echo "Download the official release from: https://github.com/xinntao/Real-ESRGAN-ncnn-vulkan/releases"
  exit 1
fi

if [ ! -d "$INPUT_DIR" ]; then
  echo "Error: Folder '$INPUT_DIR' not found."
  exit 1
fi

OUT_DIR="$INPUT_DIR/upscaled"

MODEL_4X="realesr-animevideov3"
if [ ! -f "$MODELS_DIR/realesr-animevideov3-x4.bin" ]; then
  MODEL_4X="realesrgan-x4plus"
fi

mkdir -p "$OUT_DIR"

TMP_DIR=""
cleanup() {
  if [ -n "$TMP_DIR" ] && [ -d "$TMP_DIR" ]; then
    rm -rf "$TMP_DIR"
  fi
}
trap cleanup EXIT

for video in "$INPUT_DIR"/*.mp4; do
  [ -e "$video" ] || { echo "No .mp4 files found in $INPUT_DIR"; exit 0; }
  filename=$(basename "$video" .mp4)
  echo "Upscaling $filename.mp4 ->$MODE..."

  TMP_DIR=$(mktemp -d)
  mkdir -p "$TMP_DIR/raw" "$TMP_DIR/up"

  FPS=$(ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate \
    -of default=noprint_wrappers=1:nokey=1 "$video")
  ffmpeg -loglevel error -i "$video" "$TMP_DIR/raw/frame_%05d.png"

  if [ "$MODE" = "4k" ]; then
    "$UPSCALER" -i "$TMP_DIR/raw" -o "$TMP_DIR/up" -m "$MODELS_DIR" -n "$MODEL_4X" -s 4 -f png
    ffmpeg -loglevel error -y -framerate "$FPS" -i "$TMP_DIR/up/frame_%05d.png" \
      -i "$video" -map "0:v:0" -map "1:a?" \
      -vf "scale=3840:2160:flags=lanczos" \
      -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a copy \
      "$OUT_DIR/${filename}_4k.mp4"
    echo "Saved: $OUT_DIR/${filename}_4k.mp4"
  elif [ "$MODE" = "2k" ]; then
    "$UPSCALER" -i "$TMP_DIR/raw" -o "$TMP_DIR/up" -m "$MODELS_DIR" -n "$MODEL_4X" -s 4 -f png
    ffmpeg -loglevel error -y -framerate "$FPS" -i "$TMP_DIR/up/frame_%05d.png" \
      -i "$video" -map "0:v:0" -map "1:a?" \
      -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a copy \
      "$OUT_DIR/${filename}_2k.mp4"
    echo "Saved: $OUT_DIR/${filename}_2k.mp4"
  else
    "$UPSCALER" -i "$TMP_DIR/raw" -o "$TMP_DIR/up" -m "$MODELS_DIR" -n realesr-animevideov3 -s 3 -f png
    ffmpeg -loglevel error -y -framerate "$FPS" -i "$TMP_DIR/up/frame_%05d.png" \
      -i "$video" -map "0:v:0" -map "1:a?" \
      -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a copy \
      "$OUT_DIR/${filename}_1080p.mp4"
    echo "Saved: $OUT_DIR/${filename}_1080p.mp4"
  fi

  rm -rf "$TMP_DIR"
  TMP_DIR=""
done

echo "Done! Upscaled files saved to: $OUT_DIR"
