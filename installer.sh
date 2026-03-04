#!/bin/bash
set -e

echo "========================================================"
echo "  System Installer (Linux) - powered by uv"
echo "========================================================"
echo ""

# Step 1: FFmpeg
echo "[Step 1] Installing FFmpeg (required for video processing)..."
if command -v apt-get &> /dev/null; then
    sudo apt-get update && sudo apt-get install -y ffmpeg
elif command -v dnf &> /dev/null; then
    sudo dnf install -y ffmpeg
elif command -v pacman &> /dev/null; then
    sudo pacman -Sy --noconfirm ffmpeg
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
    echo "[Step 2] Installing Python dependencies + CUDA/PyTorch acceleration..."
    uv sync --extra cuda --index-url https://download.pytorch.org/whl/cu118 --extra-index-url https://pypi.org/simple
else
    echo ""
    echo "[Step 2] Installing Python dependencies (standard, no GPU acceleration)..."
    uv sync
fi

echo ""
echo "========================================================"
echo "Installation completed successfully!"
echo "Run './run_webapp.sh' to start the application."
echo "========================================================"
