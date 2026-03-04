@echo off
chcp 65001 > nul
echo ========================================================
echo   Video Analysis System Uninstaller (Windows)
echo ========================================================
echo.

echo [Step 1] Uninstalling core libraries (Whisper, GenAI, Streamlit)...
pip uninstall -r requirements.txt -y

echo.
echo [Step 2] Uninstalling additional dependencies (dotenv)...
pip uninstall python-dotenv -y

echo.
echo [Step 3] Uninstalling GPU acceleration engine / PyTorch...
pip uninstall torch torchvision torchaudio -y

echo.
echo ========================================================
echo FFmpeg is a general-purpose audio/video processor.
echo Other programs on your computer may be using it.
echo ========================================================
set /p remove_ffmpeg="Do you want to uninstall FFmpeg too? (Y/N): "

if /i "%remove_ffmpeg%"=="Y" (
    echo.
    echo [Step 4] Uninstalling FFmpeg...
    winget uninstall -e --id Gyan.FFmpeg
) else (
    echo.
    echo [Step 4] Keeping FFmpeg on the system...
)

echo.
echo ========================================================
echo Uninstallation completed successfully!
echo ========================================================
echo.
pause
