@echo off
chcp 65001 > nul
echo ========================================================
echo   Video Analysis System Uninstaller (Windows)
echo ========================================================
echo.

echo Removing virtual environment created by uv...
if exist ".venv" (
    rmdir /s /q .venv
    echo Virtual environment (.venv) removed successfully.
) else (
    echo No virtual environment found (.venv). Nothing to remove.
)

echo.
echo ========================================================
echo FFmpeg is a general-purpose audio/video processor.
echo Other programs on your computer may be using it.
echo ========================================================
set /p remove_ffmpeg="Do you want to uninstall FFmpeg too? (Y/N): "

if /i "%remove_ffmpeg%"=="Y" (
    echo.
    echo Uninstalling FFmpeg...
    winget uninstall -e --id Gyan.FFmpeg
) else (
    echo.
    echo Keeping FFmpeg on the system...
)

echo.
echo ========================================================
echo Uninstallation completed successfully!
echo (Your global Python installation was NOT modified)
echo ========================================================
echo.
pause
