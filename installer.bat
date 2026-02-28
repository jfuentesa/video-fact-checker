@echo off
chcp 65001 > nul
echo ========================================================
echo   Instalador y Optimizador del Sistema (Windows)
echo ========================================================
echo.

echo [Paso 1] Instalando FFmpeg (necesario para procesar video)...
winget install -e --id Gyan.FFmpeg --accept-source-agreements --accept-package-agreements

echo.
echo ========================================================
echo OPTIMIZACIÓN DE RENDIMIENTO (Opcional)
echo ========================================================
echo Si tienes una tarjeta gráfica NVIDIA (GeForce GTX, RTX, etc.),
echo podemos instalar la versión acelerada por GPU para que la 
echo transcripción de los videos sea casi instantánea.
echo.
echo Si tienes gráficos Intel, AMD, o no estás seguro, elige N.
echo ========================================================
set /p usar_gpu="¿Quieres instalar la aceleración gráfica NVIDIA? (S/N): "

if /i "%usar_gpu%"=="S" (
    echo.
    echo [Paso 2] Preparando motor avanzado, esto descargará varios GBs...
    pip uninstall -y torch torchvision torchaudio
    pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
) else (
    echo.
    echo [Paso 2] Instalación estándar seleccionada. Omitiendo CUDA.
)

echo.
echo [Paso 3] Instalando Whisper, Streamlit y el resto de librerías base...
pip install -r requirements.txt

echo.
echo ========================================================
echo ¡Instalación completada con éxito!
echo ========================================================
echo.
pause