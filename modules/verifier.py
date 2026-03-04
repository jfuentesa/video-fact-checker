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

client = genai.Client(api_key=API_KEY)

def verify_data(input_json_file, output_json_file, context_preprompt, model_name=None, language="English"):
    # Use parameter model_name if provided, otherwise fallback to env variable
    actual_model = model_name if model_name else GEMINI_MODEL
    if not os.path.exists(input_json_file):
        print(f"Error: File not found at {input_json_file}")
        return

    # Read affirmations from Step 2
    with open(input_json_file, "r", encoding="utf-8") as f:
        affirmations = json.load(f)

    affirmations_text = json.dumps(affirmations, ensure_ascii=False)

    # Strict Verification Prompt
    prompt = f"""
    You are a strict Fact-Checking system.
    
    IMPORTANT: You must write your response in {language}.
    
    Your task is to analyze a list of affirmations extracted from a video and determine if they are certain or not.

    GOLDEN RULE: You MUST base your judgment ONLY AND EXCLUSIVELY on the following context text (Preprompt). 
    If an affirmation cannot be verified using ONLY this text, its MANDATORY verdict is the translation for "NOT VERIFIABLE".
    Under no circumstances use your general knowledge; only use the provided text.

    [TRUTH CONTEXT / PREPROMPT]
    {context_preprompt}
    [/TRUTH CONTEXT]

    Here is the list of affirmations in JSON format:
    {affirmations_text}

    Return a valid JSON that is a list of dictionaries. 
    For each original affirmation, keep "start", "end", "affirmation", and "speaker".
    Mandatorily add these THREE new keys to each:
    - "verdict": The verdict in {language}. Use the local equivalent for "TRUE", "FALSE" or "NOT VERIFIABLE".
    - "reason": A brief and direct justification of your verdict in {language} based on the context text.
    - "validity": A machine-readable boolean: true (if certainly TRUE), false (if certainly FALSE), or null (if NOT VERIFIABLE).
    """

    print("Verifying affirmations against your database... 🕵️‍♂️")
    
    try:
        # Generate content forcing JSON output
        response = client.models.generate_content(
            model=actual_model, 
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
            ),
        )

        verification_results = json.loads(response.text)

        # Save the final JSON with verdicts
        with open(output_json_file, "w", encoding="utf-8") as f:
            json.dump(verification_results, f, indent=4, ensure_ascii=False)

        print(f"\nVerification completed successfully! Analyzed {len(verification_results)} items.")
        print(f"Final file saved at: {output_json_file}")

    except Exception as e:
        print("\nError processing AI response:", e)
        raise e

if __name__ == "__main__":
    # Read database (preprompt) from markdown file
    db_file = "data/database.md"
    
    if not os.path.exists(db_file):
        print(f"Error: File '{db_file}' not found. Please create it.")
    else:
        with open(db_file, "r", encoding="utf-8") as f:
            context_db = f.read()
            
        verify_data("tmp/filtered_affirmations.json", "tmp/final_results.json", context_db)
