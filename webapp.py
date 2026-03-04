import streamlit as st
import json
import os

# Import your pipeline from main.py
from main import run_pipeline 

# Page configuration
st.set_page_config(page_title="Video Fact Checker", page_icon="🕵️‍♂️", layout="wide")

st.title("Video Fact Checker")
st.markdown("Analyze video affirmations and compare them with your database using AI.")
st.divider()

# --- SIDEBAR CONFIGURATION ---
st.sidebar.header("🌍 Settings")
language = st.sidebar.selectbox(
    "Analysis Language:",
    ["English", "Spanish", "French", "German", "Italian", "Portuguese"],
    index=0,
    help="The language used for transcription and AI analysis."
)
st.sidebar.divider()
st.sidebar.info(f"The system will transcribe and verify affirmations in **{language}**.")

# --- INITIALIZE VIDEO TIME MEMORY ---
if 'video_start_time' not in st.session_state:
    st.session_state.video_start_time = 0

# Two-column layout
col1, col2 = st.columns([1, 1])

with col1:
    st.header("1️⃣ Video and Context")
    
    # --- DYNAMIC VIDEO UPLOAD ---
    uploaded_file = st.file_uploader("📥 Drag or upload your video here (MP4)", type=["mp4", "mov", "avi"])
    video_path = "video/video.mp4"
    
    # If the user uploads a file, we save it, overwriting the previous one
    if uploaded_file is not None:
        os.makedirs("video", exist_ok=True)
        with open(video_path, "wb") as f:
            f.write(uploaded_file.read())
        # Reset time counter when uploading a new video
        st.session_state.video_start_time = 0
        st.success("Video uploaded and ready for analysis!")
    
    # Show current video (respecting time memory)
    if os.path.exists(video_path):
        st.video(video_path, start_time=st.session_state.video_start_time)
    else:
        st.info("Upload a video to preview it.")

    st.subheader("📚 Context Database (Preprompt)")
    
    # --- MULTISELECT FILES ---
    os.makedirs("data", exist_ok=True)
    available_files = [f for f in os.listdir("data") if f.endswith((".md", ".txt"))]
    
    if not available_files:
        st.warning("No files in the 'data/' folder. Please add context documents.")
        selected_files = []
    else:
        # Initialize in session_state if it doesn't exist, all marked by default
        if "selected_files" not in st.session_state:
            st.session_state["selected_files"] = available_files
            
        def select_all():
            st.session_state["selected_files"] = available_files
            
        def deselect_all():
            st.session_state["selected_files"] = []

        # Buttons to quickly mark or unmark all
        col_btn1, col_btn2, _ = st.columns([1.2, 1.2, 3])
        with col_btn1:
            st.button("✅ Select All", on_click=select_all, use_container_width=True)
        with col_btn2:
            st.button("❌ Deselect All", on_click=deselect_all, use_container_width=True)
            
        selected_files = st.multiselect(
            "Context files for this analysis:", 
            options=available_files, 
            key="selected_files"
        )
    
    # Read and concatenate selected files
    db_content = ""
    for filename in selected_files:
        path = os.path.join("data", filename)
        with open(path, "r", encoding="utf-8") as f:
            db_content += f"\n\n--- Source: {filename} ---\n\n" + f.read()
            
    db_content = db_content.strip()
    
    # Show text and allow in-memory editing
    new_text = st.text_area("Review or edit context here (manual changes here affect this analysis but WON'T overwrite files):", value=db_content, height=200)

    st.subheader("⚙️ Processing")
    
    # --- VIDEO CONTEXT ---
    video_context = st.text_input("Video context, who is speaking? what is it about? Also indicate terms that speech recognition might not understand.", placeholder="Example: Person X and Person Y talk about economics.", help="Providing context helps the AI identify speakers better.")
    
    # --- SKIP TRANSCRIPTION CHECKBOX ---
    skip_transcription = st.checkbox("⏭️ Skip transcription (use previous results to go faster)", 
                                       help="If you already transcribed this video and only changed the database, check this box to save time.")

    if st.button("▶️ Start Analysis", type="primary", use_container_width=True):
        if not os.path.exists(video_path) and not skip_transcription:
            st.error("Please upload a video first.")
        else:
            try:
                with st.spinner(f"Analyzing in {language} with AI... This may take a moment."):
                    run_pipeline(
                        skip_transcription=skip_transcription, 
                        video_context=video_context, 
                        db_text=new_text,
                        language=language
                    )
                
                st.success("Analysis completed successfully!")
                # Reset video time and reload
                st.session_state.video_start_time = 0
                st.rerun() 
            except Exception as e:
                error_str = str(e)
                import ast
                try:
                    # Google API might return a string containing a Python dict representation.
                    dict_start = error_str.find("{")
                    if dict_start != -1:
                        error_dict = ast.literal_eval(error_str[dict_start:])
                        clean_msg = error_dict.get("error", {}).get("message", error_str)
                        st.error(f"⚠️ Error: {clean_msg}")
                    else:
                        st.error(f"An error occurred during processing: {error_str}")
                except Exception:
                    st.error(f"An error occurred during processing: {error_str}") 

with col2:
    st.header("2️⃣ Results Report")
    results_path = "results/final_results.json"
    
    if os.path.exists(results_path):
        with open(results_path, "r", encoding="utf-8") as f:
            try:
                results = json.load(f)
            except json.JSONDecodeError:
                results = []
                
        if not results:
            st.info("No verifiable affirmations found in the results file.")
        else:
            # Draw color-coded cards based on verdict
            for index, item in enumerate(results):
                start = item.get("start", 0)
                end = item.get("end", 0)
                affirmation = item.get("affirmation", "")
                verdict = str(item.get("verdict", "")).upper()
                reason = item.get("reason", "")
                speaker = item.get("speaker", "Unknown")

                # Card container
                with st.container(border=True):
                    # Verdict text and jump button columns
                    cols_card = st.columns([4, 1])
                    
                    # Detect positivity/negativity using strict validity key
                    validity = item.get("validity") # true, false, or null (None in Python)
                    
                    if validity is True:
                        st.success(f"✅ **[{start}s - {end}s] {speaker} | {verdict}**\n\n*{affirmation}*\n\n**Reason:** {reason}")
                    elif validity is False:
                        st.error(f"❌ **[{start}s - {end}s] {speaker} | {verdict}**\n\n*{affirmation}*\n\n**Reason:** {reason}")
                    else:
                        st.warning(f"⚠️ **[{start}s - {end}s] {speaker} | {verdict}**\n\n*{affirmation}*\n\n**Reason:** {reason}")
                    
                    with cols_card[1]:
                        # Button to update video time and reload
                        if st.button(f"⏱️ See {start}s", key=f"btn_jump_{index}"):
                            st.session_state.video_start_time = int(start)
                            st.rerun()
    else:
        st.info("No results to show yet. Click 'Start Analysis' in the left column.")
