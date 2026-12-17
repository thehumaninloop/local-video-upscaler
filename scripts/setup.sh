#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
TARGET_DIR="$REPO_ROOT/tools/realesrgan"
VERSION="v0.2.0"

OS="$(uname -s)"
if [ "$OS" = "Darwin" ]; then
  ZIP_NAME="realesrgan-ncnn-vulkan-${VERSION}-macos.zip"
elif [ "$OS" = "Linux" ]; then
  ZIP_NAME="realesrgan-ncnn-vulkan-${VERSION}-ubuntu.zip"
else
  echo "Unsupported OS: $OS. Download manually from:"
  echo "https://github.com/xinntao/Real-ESRGAN-ncnn-vulkan/releases/tag/${VERSION}"
  exit 1
fi

URL="https://github.com/xinntao/Real-ESRGAN-ncnn-vulkan/releases/download/${VERSION}/${ZIP_NAME}"

mkdir -p "$TARGET_DIR"
TMP_ZIP="$(mktemp -t realesrgan.XXXXXX.zip)"

echo "Downloading official Real-ESRGAN (${VERSION}) for ${OS}..."
curl -fL "$URL" -o "$TMP_ZIP"

echo "Extracting to ${TARGET_DIR}..."
unzip -oq "$TMP_ZIP" -d "$TARGET_DIR"
rm -f "$TMP_ZIP"

# Ensure executable permissions
chmod +x "$TARGET_DIR/realesrgan-ncnn-vulkan"
if [ -f "$REPO_ROOT/scripts/upscale.sh" ]; then
  chmod +x "$REPO_ROOT/scripts/upscale.sh"
fi

# Remove macOS quarantine flag so Gatekeeper doesn't block the unsigned binary
if [ "$OS" = "Darwin" ]; then
  xattr -dr com.apple.quarantine "$TARGET_DIR" 2>/dev/null || true
fi

echo "Done! Real-ESRGAN is installed in tools/realesrgan/"
echo "Run: ./scripts/upscale.sh <your-video-folder>"
