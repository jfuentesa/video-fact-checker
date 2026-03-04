@echo off
chcp 65001 > nul
echo ========================================================
echo   Video Analysis System Uninstaller (Windows)
echo ========================================================
echo.

echo Removing virtual environment created by uv...
if not exist ".venv" goto :NO_VENV
rmdir /s /q .venv
echo Virtual environment removed successfully.
goto :FFMPEG_CHECK

:NO_VENV
echo No virtual environment folder found. Nothing to remove.

:FFMPEG_CHECK
echo.
echo ========================================================
echo FFmpeg is a general-purpose audio/video processor.
echo Other programs on your computer may be using it.
echo ========================================================
set /p remove_ffmpeg="Do you want to uninstall FFmpeg too? (Y/N): "

if /i "%remove_ffmpeg%"=="Y" goto :REMOVE_FFMPEG
goto :END

:REMOVE_FFMPEG
echo.
echo Uninstalling FFmpeg...
winget uninstall -e --id Gyan.FFmpeg
goto :END

:END
echo.
echo ========================================================
echo Uninstallation completed successfully!
echo.
echo Your global Python installation was NOT modified.
echo ========================================================
echo.
pause
