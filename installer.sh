#!/bin/bash
set -e

echo "========================================================"
echo "  Video Fact Checker Installer - powered by uv"
echo "========================================================"
echo ""

# Step 1: FFmpeg
echo "[Step 1] Checking/Installing FFmpeg (required for video processing)..."
if command -v apt-get &> /dev/null; then
    sudo apt-get update && sudo apt-get install -y ffmpeg
elif command -v dnf &> /dev/null; then
    sudo dnf install -y ffmpeg
elif command -v pacman &> /dev/null; then
    sudo pacman -Sy --noconfirm ffmpeg
elif command -v brew &> /dev/null; then
    brew install ffmpeg
elif command -v winget.exe &> /dev/null; then
    winget.exe install -e --id Gyan.FFmpeg --accept-source-agreements --accept-package-agreements || echo "FFmpeg installation check finished."
else
    echo "WARNING: Could not detect your package manager. Please install FFmpeg manually."
    echo "  See: https://ffmpeg.org/download.html"
fi

echo ""
echo "========================================================"
echo "PERFORMANCE OPTIMIZATION (Optional)"
echo "========================================================"
echo "If you have an NVIDIA graphics card (GeForce GTX, RTX, etc.),"
echo "we can install the GPU-accelerated version so that"
echo "video transcription is almost instant."
echo ""
echo "If you have Intel or AMD graphics, or are unsure, choose N."
echo "========================================================"
read -rp "Do you want to install NVIDIA graphics acceleration? (y/N): " use_gpu

if [[ "${use_gpu,,}" == "y" ]]; then
    echo ""
    echo "[Step 2] Installing dependencies + NVIDIA GPU acceleration..."
    uv sync --extra cuda --index-url https://download.pytorch.org/whl/cu118 --extra-index-url https://pypi.org/simple
else
    echo ""
    echo "[Step 2] Installing standard dependencies..."
    uv sync
fi

echo ""
echo "========================================================"
echo "Installation completed successfully!"
echo "Run './run_webapp.sh' to start the application."
echo "========================================================"
