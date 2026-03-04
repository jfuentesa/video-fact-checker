import whisper
import json
import os
import sys

from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get Whisper model size from environment, default to "small"
WHISPER_MODEL_SIZE = os.getenv("WHISPER_MODEL_SIZE", "small")

def transcribe_video(video_path, model_size=None, video_context=""):
    if not os.path.exists(video_path):
        print(f"Error: File not found at '{video_path}'.")
        return None

    # Use parameter model_size if provided, otherwise fallback to env variable
    actual_model_size = model_size if model_size else WHISPER_MODEL_SIZE

    print(f"\n[1/3] Loading Whisper AI model ('{actual_model_size}')...")
    model = whisper.load_model(actual_model_size)

    print(f"[2/3] Listening and transcribing '{video_path}' (this may take a few minutes)...")
    
    # Configure initial prompt if context exists to guide Whisper with proper names or terms
    options = {} # Default to auto-detect or "en" if you want to force English: {"language": "en"}
    if video_context:
        options["initial_prompt"] = video_context
        
    result = model.transcribe(video_path, **options)

    print("[3/3] Structuring data...")
    sentences_with_time = []
    
    for segment in result["segments"]:
        sentences_with_time.append({
            "start": round(segment["start"], 2),
            "end": round(segment["end"], 2),
            "text": segment["text"].strip()
        })

    return sentences_with_time

if __name__ == "__main__":
    # Look for a video named "video.mp4" in the same folder
    input_video = "video/video.mp4" 
    
    transcription = transcribe_video(input_video, video_context="Discussing technology, AI, and verification.")
    
    if transcription:
        # Save results to a JSON file for Step 3
        output_file = "tmp/output_transcription.json"
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(transcription, f, indent=4, ensure_ascii=False)
            
