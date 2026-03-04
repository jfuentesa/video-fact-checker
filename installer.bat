@echo off
chcp 65001 > nul
echo ========================================================
echo   System Installer and Optimizer (Windows)
echo ========================================================
echo.

echo [Step 1] Installing FFmpeg (required for video processing)...
winget install -e --id Gyan.FFmpeg --accept-source-agreements --accept-package-agreements

echo.
echo ========================================================
echo PERFORMANCE OPTIMIZATION (Optional)
echo ========================================================
echo If you have an NVIDIA graphics card (GeForce GTX, RTX, etc.),
echo we can install the GPU-accelerated version so that
echo video transcription is almost instant.
echo.
echo If you have Intel or AMD graphics, or are unsure, choose N.
echo ========================================================
set /p use_gpu="Do you want to install NVIDIA graphics acceleration? (Y/N): "

if /i "%use_gpu%"=="Y" (
    echo.
    echo [Step 2] Preparing advanced engine, this will download several GBs...
    pip uninstall -y torch torchvision torchaudio
    pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
) else (
    echo.
    echo [Step 2] Standard installation selected. Skipping CUDA.
)

echo.
echo [Step 3] Installing Whisper, Streamlit, and core libraries...
pip install -r requirements.txt

echo.
echo ========================================================
echo Installation completed successfully!
echo ========================================================
echo.
pause