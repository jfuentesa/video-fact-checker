import whisper
import json
import os
import sys

def transcribe_video(ruta_video, modelo_tamano="small", contexto_video=""):
    if not os.path.exists(ruta_video):
        print(f"Error: No se encontró el archivo '{ruta_video}'.")
        return None

    print(f"\n[1/3] Cargando el modelo de IA Whisper ('{modelo_tamano}')...")
    modelo = whisper.load_model(modelo_tamano)

    print(f"[2/3] Escuchando y transcribiendo '{ruta_video}' (esto puede tardar unos minutos)...")
    
    # Configuramos el prompt inicial si existe contexto, para guiar a Whisper con nombres propios o términos
    opciones = {"language": "es"}
    if contexto_video:
        opciones["initial_prompt"] = contexto_video
        
    resultado = modelo.transcribe(ruta_video, **opciones)

    print("[3/3] Estructurando los datos...")
    frases_con_tiempo = []
    
    for segmento in resultado["segments"]:
        frases_con_tiempo.append({
            "start": round(segmento["start"], 2),
            "end": round(segmento["end"], 2),
            "text": segmento["text"].strip()
        })

    return frases_con_tiempo

if __name__ == "__main__":
    # Busca un video llamado "video.mp4" en la misma carpeta
    video_entrada = "video/video.mp4" 
    
    transcripcion = transcribe_video(video_entrada, contexto_video="Se mencionan políticos como Pedro Sánchez, Yolanda Díaz, etc.")
    
    if transcripcion:
        # Guardamos el resultado en un archivo JSON para el Paso 3
        archivo_salida = "tmp/output_transcription.json"
        with open(archivo_salida, "w", encoding="utf-8") as f:
            json.dump(transcripcion, f, indent=4, ensure_ascii=False)
            
