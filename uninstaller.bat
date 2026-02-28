@echo off
chcp 65001 > nul
echo ========================================================
echo   Desinstalador del Sistema de Video Análisis (Windows)
echo ========================================================
echo.

echo [Paso 1] Desinstalando librerías base (Whisper, GenAI, Streamlit)...
pip uninstall -r requirements.txt -y

echo.
echo [Paso 2] Desinstalando dependencias adicionales (dotenv)...
pip uninstall python-dotenv -y

echo.
echo [Paso 3] Desinstalando motor de aceleración por GPU / PyTorch...
pip uninstall torch torchvision torchaudio -y

echo.
echo ========================================================
echo FFmpeg es un procesador de audio/video de uso general.
echo Es probable que otros programas de tu equipo lo usen.
echo ========================================================
set /p desinstalar_ffmpeg="¿Quieres desinstalar FFmpeg también? (S/N): "

if /i "%desinstalar_ffmpeg%"=="S" (
    echo.
    echo [Paso 4] Desinstalando FFmpeg...
    winget uninstall -e --id Gyan.FFmpeg
) else (
    echo.
    echo [Paso 4] Conservando FFmpeg en el sistema...
)

echo.
echo ========================================================
echo ¡Desinstalación completada con éxito!
echo ========================================================
echo.
pause
