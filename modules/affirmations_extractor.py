import json
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables from .env file
load_dotenv()

# Get API KEY and model from environment
API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

if not API_KEY:
    raise ValueError("API KEY not found. Please set GEMINI_API_KEY in the .env file.")

# Initialize client with the new library
client = genai.Client(api_key=API_KEY)

def extract_affirmations(input_json_file, output_json_file, video_context="", model_name=None, language="English"):
    # Use parameter model_name if provided, otherwise fallback to env variable
    actual_model = model_name if model_name else GEMINI_MODEL
    if not os.path.exists(input_json_file):
        print(f"Error: File not found at {input_json_file}")
        return

    # Read transcription from Step 1
    with open(input_json_file, "r", encoding="utf-8") as f:
        transcription = json.load(f)

    transcription_text = json.dumps(transcription, ensure_ascii=False)

    # The Prompt - Dynamic Language Instruction
    prompt = f"""
    You are an expert data analysis assistant. Your goal is to filter the following video transcription.
    
    IMPORTANT: You must output everything in {language}. 
    This includes the content of the affirmations and the description/name of the speaker.
    
    Ignore greetings, farewells, subjective opinions, jokes, or filler phrases.
    Extract ONLY sentences containing factual affirmations, objective data, or metrics that can be verified (fact-checking).

    Video context (will help you identify who is speaking):
    {video_context if video_context else "Not specified."}

    You must return a valid JSON with a list of dictionaries. 
    Each dictionary must have the keys: "start", "end", "affirmation", and "speaker".
    In "speaker", indicate ONLY the name of who says the affirmation. 
    Do NOT include job titles, positions, or any additional information. 
    If you cannot deduce the name, use "Unknown".

    Original Transcription:
    {transcription_text}
    """

    print("Sending transcription to AI to filter data...")
    
    try:
        # Generate content forcing JSON output
        response = client.models.generate_content(
            model=actual_model,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
            ),
        )

        # Load text directly to JSON
        affirmations = json.loads(response.text)

        # Save the new clean JSON
        with open(output_json_file, "w", encoding="utf-8") as f:
            json.dump(affirmations, f, indent=4, ensure_ascii=False)

        print(f"\nSuccess! Extracted {len(affirmations)} verifiable affirmations.")
        print(f"Saved to: {output_json_file}")

    except Exception as e:
        print("\nError processing AI response:", e)
        raise e

if __name__ == "__main__":
    # Ensure file names match your folder structure
    extract_affirmations("tmp/output_transcription.json", "tmp/filtered_affirmations.json")
