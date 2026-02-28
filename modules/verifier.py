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

client = genai.Client(api_key=API_KEY)

def verificar_datos(archivo_json_entrada, archivo_json_salida, preprompt_contexto):
    if not os.path.exists(archivo_json_entrada):
        print(f"Error: No se encontró el archivo {archivo_json_entrada}")
        return

    # Leer las afirmaciones del Paso 3
    with open(archivo_json_entrada, "r", encoding="utf-8") as f:
        afirmaciones = json.load(f)

    texto_afirmaciones = json.dumps(afirmaciones, ensure_ascii=False)

    # El Prompt Estricto de Verificación
    prompt = f"""
    Eres un sistema estricto de Fact-Checking (Verificación de hechos).
    Tu tarea es analizar una lista de afirmaciones extraídas de un video y comprobar si son ciertas, FALSAS o NO VALORABLES.

    REGLA DE ORO: DEBES basarte ÚNICA Y EXCLUSIVAMENTE en el siguiente texto de contexto (Preprompt). 
    Si una afirmación no se puede comprobar usando SOLO este texto, su veredicto OBLIGATORIO es "NO VALORABLE".
    Bajo ningún concepto uses tu conocimiento general de internet, solo mi texto.

    [CONTEXTO DE VERDAD / PREPROMPT]
    {preprompt_contexto}
    [/CONTEXTO DE VERDAD]

    A continuación te paso la lista de afirmaciones en formato JSON:
    {texto_afirmaciones}

    Devuelve un JSON válido que sea una lista de diccionarios. 
    Por cada afirmación original, mantén "start", "end", "affirmation" y "speaker".
    Añade obligatoriamente estas dos claves nuevas a cada una:
    - "verdict": Solo puede ser "CIERTO", "FALSO" o "NO VALORABLE".
    - "reason": Una breve y directa justificación de tu veredicto basada en el texto del contexto.
    """

    print("Verificando las afirmaciones contra tu base de datos... 🕵️‍♂️")
    
    try:
        # Usamos el modelo que descubrimos que te funciona
        response = client.models.generate_content(
            model='models/gemini-2.5-flash', 
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
            ),
        )

        resultado_verificacion = json.loads(response.text)

        # Guardamos el JSON final con los veredictos
        with open(archivo_json_salida, "w", encoding="utf-8") as f:
            json.dump(resultado_verificacion, f, indent=4, ensure_ascii=False)

        print(f"\n¡Verificación completada con éxito! Se han analizado {len(resultado_verificacion)} datos.")
        print(f"Archivo final guardado en: {archivo_json_salida}")

    except Exception as e:
        print("\nHubo un error al procesar la respuesta de la IA:", e)
        raise e

if __name__ == "__main__":
    # Lee la base de datos (preprompt) desde el archivo de texto
    archivo_db = "data/database.md"
    
    if not os.path.exists(archivo_db):
        print(f"Error: No se encontró el archivo '{archivo_db}'. Por favor créalo.")
    else:
        with open(archivo_db, "r", encoding="utf-8") as f:
            mi_base_de_datos = f.read()
            
        verificar_datos("tmp/filtered_affirmations.json", "tmp/final_results.json", mi_base_de_datos)