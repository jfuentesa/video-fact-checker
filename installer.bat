@echo off
chcp 65001 > nul
echo ========================================================
echo   Video Fact Checker Installer - powered by uv
echo ========================================================
echo.

echo [Step 1] Checking/Installing FFmpeg (required for video processing)...
winget install -e --id Gyan.FFmpeg --accept-source-agreements --accept-package-agreements || echo FFmpeg check/install finished.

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

if /i "%use_gpu%"=="Y" goto USE_CUDA
goto USE_CPU

:USE_CUDA
echo.
echo [Step 2] Installing dependencies + NVIDIA GPU acceleration...
uv sync --extra cuda --index-url https://download.pytorch.org/whl/cu118 --extra-index-url https://pypi.org/simple
goto END

:USE_CPU
echo.
echo [Step 2] Installing standard dependencies...
uv sync
goto END

:END
echo.
echo ========================================================
echo Installation completed successfully!
echo Run 'run_webapp.bat' to start the application.
echo ========================================================
echo.
pause