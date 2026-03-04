#!/bin/bash
set -e

echo "========================================================"
echo "  Video Fact Checker Uninstaller (Linux)"
echo "========================================================"
echo ""

echo "Removing virtual environment created by uv..."
if [ -d ".venv" ]; then
    rm -rf .venv
    echo "Virtual environment (.venv) removed successfully."
else
    echo "No virtual environment found (.venv). Nothing to remove."
fi

echo ""
echo "========================================================"
echo "FFmpeg is a general-purpose audio/video processor."
echo "Other programs on your computer may be using it."
echo "========================================================"
read -rp "Do you want to uninstall FFmpeg too? (y/N): " remove_ffmpeg

if [[ "${remove_ffmpeg,,}" == "y" ]]; then
    echo ""
    echo "Uninstalling FFmpeg..."
    if command -v apt-get &> /dev/null; then
        sudo apt-get remove -y ffmpeg
    elif command -v dnf &> /dev/null; then
        sudo dnf remove -y ffmpeg
    elif command -v pacman &> /dev/null; then
        sudo pacman -R --noconfirm ffmpeg
    else
        echo "WARNING: Could not detect your package manager. Please uninstall FFmpeg manually."
    fi
else
    echo ""
    echo "Keeping FFmpeg on the system..."
fi

echo ""
echo "========================================================"
echo "Uninstallation completed successfully!"
echo "(Your global Python installation was NOT modified)"
echo "========================================================"
