# 🕵️‍♂️ Sistema Automático de Fact-Checking en Video

Este proyecto es una herramienta de IA diseñada para extraer afirmaciones basadas en hechos de un video (mediante reconocimiento de voz) y verificarlas automáticamente contra una base de conocimientos documentada por el usuario (archivos de texto locales).

Utiliza **Whisper** (de OpenAI) para transcripción de audio offline y **Google Gemini (GenAI)** para extracción y verificación de datos.

---

## 🛠️ Requisitos Previos

Antes de empezar, asegúrate de tener instalados en tu sistema operativo:

1. **Python 3.9 o superior:** [Descargar Python](https://www.python.org/downloads/) (Asegúrate de marcar "Add Python to PATH" durante la instalación).
2. **Git:** [Descargar Git](https://git-scm.com/downloads) (Para clonar el repositorio).
3. **Una API KEY de Google Gemini:** Es gratuita y puedes obtenerla desde [Google AI Studio](https://aistudio.google.com/app/apikey).

---

## 🚀 Instalación y Puesta en Marcha

Sigue estos pasos desde el momento en que obtienes el repositorio para poner el sistema en funcionamiento en **Windows**:

### 1. Clonar el repositorio
Abre tu consola o terminal y clona el proyecto en tu máquina local:
```bash
git clone <URL_DEL_REPOSITORIO>
cd <CARPETA_DEL_REPOSITORIO>/src
```

### 2. Configurar la clave de la API (API Key)
El sistema necesita conectarse a la API de Google Gemini para funcionar.
1. En la carpeta `src`, crea un archivo nuevo llamado exactamente `.env`.
2. Ábrelo con el bloc de notas o cualquier editor de texto y añade la siguiente línea, reemplazando `TU_CLAVE_AQUI` por la clave real que obtuviste en Google AI Studio:
```env
GEMINI_API_KEY=TU_CLAVE_AQUI
```
3. Guarda y cierra el archivo.

### 3. Instalar dependencias del sistema y de Python
Hemos preparado un instalador automático para Windows que configurará todo por ti (FFmpeg, Whisper, PyTorch, Streamlit, etc.):

1. Haz doble clic en el archivo **`installer.bat`**.
2. Sigue las instrucciones en pantalla. Se te preguntará si tienes una tarjeta gráfica NVIDIA para instalar la versión acelerada por GPU (recomendado si tienes una tarjeta RTX o GTX, ya que acelera la transcripción enormemente).
3. Espera a que termine. Todo el proceso tomará varios minutos dependiendo de tu velocidad de internet.

---

## 🖥️ Uso del Sistema (Interfaz Web)

Una vez que la instalación haya terminado de forma exitosa, arrancar el sistema es muy sencillo:

1. Abre tu terminal en la carpeta `src`.
2. Ejecuta el siguiente comando para iniciar la interfaz gráfica:
```bash
run_webapp.bat
```
3. Se abrirá automáticamente una pestaña en tu navegador web.

### Flujo de trabajo en la aplicación:
* **Contexto (Preprompt):** Añade archivos `.md` o `.txt` a la carpeta `data/`. Esos serán tu "base de datos de la verdad". Dentro de la app web podrás seleccionar cuáles quieres aplicar para el análisis en bloque mediante un menú desplegable.
* **Subir Video:** Arrastra tu video `.mp4` a la caja de subida en la sección izquierda.
* **Información del Contexto:** Escribe un breve resumen de quiénes hablan en el video. Esto ayudará enormemente a que el sistema identifique a los ponentes.
* **Iniciar Análisis:** Haz clic en el botón principal. El sistema transcribirá (si no seleccionaste omitir), extraerá afirmaciones factuales y dictaminará (CIERTO, FALSO o NO VALORABLE) pintando tarjetas interactivas de resultados. Podrás hacer clic en el botón con el tiempo para saltar directamente a ese momento del video.

---

## 🧹 Desinstalación

Si necesitas desmontar el entorno y las dependencias (por ejemplo, si vas a mover el bot o quieres hacer limpieza de espacio):
* Haz doble clic en **`uninstaller.bat`**.
* El script eliminará automáticamente las librerías de IA. Además, te consultará si también deseas desinstalar la herramienta genérica de video `FFmpeg` del equipo.

---

## 📂 Estructura Principal de Carpetas

* `data/` : Directorio donde debes guardar tus archivos de contexto de verdad (.md o .txt).
* `modules/` : Archivos lógicos y de ejecución.
* `results/` : Aquí se guarda el informe json final validado.
* `tmp/` : Guarda archivos temporales como las transcripciones puras y afirmaciones antes del filtro.
* `video/` : Directorio interno para alojar el video subido.
* `webapp.py` : Aplicación GUI manejada por Streamlit.
* `main.py` : Orquestador del pipeline.
