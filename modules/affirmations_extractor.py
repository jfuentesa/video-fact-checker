import json
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Cargar variables de entorno desde el archivo .env
load_dotenv()

# Obtener la API KEY desde el entorno
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("No se encontró la API KEY. Asegúrate de configurar GEMINI_API_KEY en el archivo .env")

# Inicializamos el cliente con la nueva librería
client = genai.Client(api_key=API_KEY)



def extract_affirmations(archivo_json_entrada, archivo_json_salida, contexto_video=""):
    if not os.path.exists(archivo_json_entrada):
        print(f"Error: No se encontró el archivo {archivo_json_entrada}")
        return

    # Leer la transcripción del Paso 2
    with open(archivo_json_entrada, "r", encoding="utf-8") as f:
        transcripcion = json.load(f)

    texto_transcripcion = json.dumps(transcripcion, ensure_ascii=False)

    # El Prompt
    prompt = f"""
    Eres un asistente experto en análisis de datos. Tu objetivo es filtrar la siguiente transcripción de un video.
    Ignora los saludos, despedidas, opiniones subjetivas, chistes o frases vacías.
    Extrae ÚNICAMENTE las frases que contengan afirmaciones de hechos, datos objetivos o métricas que puedan ser verificadas (fact-checking).

    Contexto sobre el video (te ayudará a identificar quién habla):
    {contexto_video if contexto_video else "No especificado."}

    Debes devolver un JSON válido con una lista de diccionarios. 
    Cada diccionario debe tener las claves: "start", "end", "affirmation" y "speaker".
    En "speaker", indica el nombre o una descripción breve de quién enuncia la afirmación (si no puedes deducirlo, pon "Desconocido").

    Transcripción original:
    {texto_transcripcion}
    """

    print("Enviando transcripción a la IA para filtrar datos... ⏳")
    
    try:
        # Generamos el contenido forzando salida JSON
        response = client.models.generate_content(
            model='models/gemini-2.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
            ),
        )

        # Cargamos el texto directamente a JSON
        afirmaciones = json.loads(response.text)

        # Guardamos el nuevo JSON limpio
        with open(archivo_json_salida, "w", encoding="utf-8") as f:
            json.dump(afirmaciones, f, indent=4, ensure_ascii=False)

        print(f"\n¡Éxito! Se han extraído {len(afirmaciones)} afirmaciones verificables.")
        print(f"Guardado en: {archivo_json_salida}")

    except Exception as e:
        print("\nHubo un error al procesar la respuesta de la IA:", e)
        raise e

if __name__ == "__main__":
    # Asegúrate de que los nombres de los archivos coinciden con los de tu carpeta
    extract_affirmations("tmp/output_transcription.json", "tmp/filtered_affirmations.json")
