import json
import os
import argparse

from modules.transcriptor import transcribe_video
from modules.affirmations_extractor import extract_affirmations
from modules.verifier import verificar_datos

def run_pipeline(skip_transcription=False, contexto_video="", texto_db=None):
    print("==================================================")
    print(" INICIANDO PIPELINE DE VIDEO ANÁLISIS")
    print("==================================================\n")

    # Archivos y rutas configurables
    video_entrada = "video/video.mp4" 
    archivo_transcripcion = "tmp/output_transcription.json"
    archivo_afirmaciones = "tmp/filtered_affirmations.json"
    archivo_final = "results/final_results.json"
    archivo_db = "data/database.md"
    
    # Nos aseguramos de que el directorio tmp exista
    os.makedirs("tmp", exist_ok=True)
    os.makedirs("results", exist_ok=True)
    
    # -------------------------------------------------------------
    # PASO 1: Transcripción
    # -------------------------------------------------------------
    if not skip_transcription:
        print(">>> PASO 1: TRANSCRIPCIÓN DEL VIDEO")
        if not os.path.exists(video_entrada):
            raise FileNotFoundError(f"No se encontró el video en '{video_entrada}', cancelando el pipeline.")
            
        transcripcion = transcribe_video(video_entrada, contexto_video=contexto_video)
        if transcripcion:
            with open(archivo_transcripcion, "w", encoding="utf-8") as f:
                json.dump(transcripcion, f, indent=4, ensure_ascii=False)
        else:
            raise RuntimeError("La transcripción ha fallado, cancelando el pipeline.")
    else:
        print(">>> PASO 1: TRANSCRIPCIÓN DEL VIDEO (SALTADO)")
        if not os.path.exists(archivo_transcripcion):
            print(f"Advertencia: Se omitió la transcripción pero no existe el archivo '{archivo_transcripcion}'. El paso 2 fallará.")
        
    # -------------------------------------------------------------
    # PASO 2: Extracción de afirmaciones
    # -------------------------------------------------------------
    print("\n>>> PASO 2: EXTRACCIÓN DE AFIRMACIONES DEL TEXTO")
    if not os.path.exists(archivo_transcripcion):
        raise FileNotFoundError(f"No se encontró '{archivo_transcripcion}' para analizar.")
        
    extract_affirmations(archivo_transcripcion, archivo_afirmaciones, contexto_video)

    # -------------------------------------------------------------
    # PASO 3: Fact-Checking / Verificación
    # -------------------------------------------------------------
    print("\n>>> PASO 3: FACT-CHECKING DE LAS AFIRMACIONES")
    if not os.path.exists(archivo_afirmaciones):
        raise FileNotFoundError(f"No se encontraron afirmaciones filtradas en '{archivo_afirmaciones}'.")
        
    if texto_db is not None:
        mi_base_de_datos = texto_db
    else:
        if not os.path.exists(archivo_db):
             raise FileNotFoundError(f"No se encontró la base de datos de contexto en '{archivo_db}'. Por favor créala.")
        with open(archivo_db, "r", encoding="utf-8") as f:
            mi_base_de_datos = f.read()
            
    verificar_datos(archivo_afirmaciones, archivo_final, mi_base_de_datos)
    
    print("\n==================================================")
    print(f" PROCESO COMPLETADO EXITOSAMENTE! 🚀")
    print(f" Los resultados finales están en: {archivo_final}")
    print("==================================================")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ejecutar el pipeline de video análisis.")
    parser.add_argument(
        "--skip-transcription", 
        action="store_true", 
        help="Omite el paso de transcripción del video (útil si ya tienes el JSON generado)"
    )
    
    parser.add_argument(
        "--context", 
        type=str,
        default="",
        help="Contexto sobre quiénes están hablando en el video para ayudar a la IA (ej. 'Hablan X e Y')"
    )
    
    args = parser.parse_args()
    
    run_pipeline(skip_transcription=args.skip_transcription, contexto_video=args.context)
