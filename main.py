import json
import os
import argparse

from modules.transcriptor import transcribe_video
from modules.affirmations_extractor import extract_affirmations
from modules.verifier import verify_data

def run_pipeline(skip_transcription=False, video_context="", db_text=None, language="English"):
    print("==================================================")
    print(" INITIATING VIDEO ANALYSIS PIPELINE")
    print("==================================================\n")

    # Mapping common languages to ISO codes for Whisper
    language_map = {
        "English": "en",
        "Spanish": "es",
        "French": "fr",
        "German": "de",
        "Italian": "it",
        "Portuguese": "pt"
    }
    whisper_lang = language_map.get(language, "en")

    # Configurable files and paths
    input_video = "video/video.mp4" 
    transcription_file = "tmp/output_transcription.json"
    affirmations_file = "tmp/filtered_affirmations.json"
    results_file = "results/final_results.json"
    db_file = "data/database.md"
    
    # Ensure directories exist
    os.makedirs("tmp", exist_ok=True)
    os.makedirs("results", exist_ok=True)
    
    # -------------------------------------------------------------
    # STEP 1: Transcription
    # -------------------------------------------------------------
    if not skip_transcription:
        print(f">>> STEP 1: VIDEO TRANSCRIPTION ({language})")
        if not os.path.exists(input_video):
            raise FileNotFoundError(f"Video not found at '{input_video}', cancelling pipeline.")
            
        transcription = transcribe_video(input_video, video_context=video_context, language=whisper_lang)
        if transcription:
            with open(transcription_file, "w", encoding="utf-8") as f:
                json.dump(transcription, f, indent=4, ensure_ascii=False)
        else:
            raise RuntimeError("Transcription failed, cancelling pipeline.")
    else:
        print(">>> STEP 1: VIDEO TRANSCRIPTION (SKIPPED)")
        if not os.path.exists(transcription_file):
            print(f"Warning: Transcription skipped but '{transcription_file}' does not exist. Step 2 will fail.")
        
    # -------------------------------------------------------------
    # STEP 2: Affirmations Extraction
    # -------------------------------------------------------------
    print(f"\n>>> STEP 2: EXTRACTING AFFIRMATIONS FROM TEXT ({language})")
    if not os.path.exists(transcription_file):
        raise FileNotFoundError(f"'{transcription_file}' not found for analysis.")
        
    extract_affirmations(transcription_file, affirmations_file, video_context, language=language)

    # -------------------------------------------------------------
    # STEP 3: Fact-Checking / Verification
    # -------------------------------------------------------------
    print(f"\n>>> STEP 3: FACT-CHECKING AFFIRMATIONS ({language})")
    if not os.path.exists(affirmations_file):
        raise FileNotFoundError(f"No filtered affirmations found in '{affirmations_file}'.")
        
    if db_text is not None:
        context_database = db_text
    else:
        if not os.path.exists(db_file):
             raise FileNotFoundError(f"Context database '{db_file}' not found. Please create it.")
        with open(db_file, "r", encoding="utf-8") as f:
            context_database = f.read()
            
    verify_data(affirmations_file, results_file, context_database, language=language)
    
    print("\n==================================================")
    print(f" PROCESS COMPLETED SUCCESSFULLY! 🚀")
    print(f" Final results are in: {results_file}")
    print("==================================================")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the video analysis pipeline.")
    parser.add_argument(
        "--skip-transcription", 
        action="store_true", 
        help="Skip the video transcription step (useful if you already have the generated JSON)"
    )
    
    parser.add_argument(
        "--context", 
        type=str,
        default="",
        help="Context about who is speaking in the video to help the AI (e.g. 'Person X and Person Y are talking')"
    )
    
    args = parser.parse_args()
    
    run_pipeline(skip_transcription=args.skip_transcription, video_context=args.context)
