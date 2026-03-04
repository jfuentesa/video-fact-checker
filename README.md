# Video Fact Checker

**video-fact-checker** is an AI tool designed to extract factual affirmations from a video (via speech recognition) and automatically verify them against a documented knowledge base (local text files).

It uses **Whisper** (by OpenAI) for offline audio transcription and **Google Gemini (GenAI)** for data extraction and verification.

---

## 🌍 Potential Impact & Use Cases

This tool is designed to provide horizontal, decentralized fact-checking. By grounding the AI in **your own data**, it eliminates hallucinations and ensures that verdicts are auditable and based on verifiable sources.

### 🏛️ Transparency & Democracy
- **Live Debates & Speeches**: Compare political claims against official government reports, budgets, or electoral programs in real-time.
- **Accountability**: Verify if public statements align with historical records or official statistics (e.g., Eurostat, Census data).

### 📰 Fighting Disinformation
- **Viral Video Verification**: Quickly analyze trending social media videos against trusted scientific reports or official guidelines (e.g., WHO, NGOs).
- **Media Literacy**: Empower users to critically analyze the content they consume by cross-referencing it with reliable documentation.

### 🎓 Education & Journalism
- **Lecture Auditing**: Ensure that recorded lectures or educational content stay consistent with the official syllabus or textbooks.
- **Data Journalism**: Automate the tedious manual process of verifying interview facts against public databases or investigative reports.

### ⚖️ Legal & Medical
- **Statement Verification**: Compare video testimonies or meetings against existing contracts or legal regulations.
- **Medical Accuracy**: Verify health-related video content against peer-reviewed medical journals or clinical guidelines.

---

## Prerequisites

Before you begin, ensure you have the following installed on your operating system:

1. **uv** (Python package manager): Install it with `pip install uv` or via the [official installer](https://docs.astral.sh/uv/getting-started/installation/). This replaces pip and virtualenv.
2. **Git:** [Download Git](https://git-scm.com/downloads) (To clone the repository).
3. **A Google Gemini API KEY:** It's free and can be obtained from [Google AI Studio](https://aistudio.google.com/app/apikey).

---

## Installation and Setup

Follow these steps to get the system running on **Windows**:

### 1. Clone the repository
Open your console or terminal and clone the project to your local machine:
```bash
git clone <REPOSITORY_URL>
cd video-fact-checker/src
```

### 2. Configure the API Key
The system needs to connect to the Google Gemini API to function.
1. Copy the provided template: `cp .env.example .env` (Linux) or duplicate the file manually (Windows).
2. Open `.env` with any text editor and replace `your_api_key_here` with your actual key from Google AI Studio:
```env
GEMINI_API_KEY=your_actual_key_here
```
3. Save and close the file. The `.env` file is already listed in `.gitignore` and will **never** be committed to the repository.

### 3. Install system and Python dependencies
We have prepared automatic installers for both Windows and Linux:

| Platform | Command |
| :--- | :--- |
| **Windows** | Double-click **`installer.bat`** |
| **Linux** | `chmod +x installer.sh && ./installer.sh` |

Follow the on-screen instructions. You will be asked if you have an NVIDIA graphics card to install the GPU-accelerated version (recommended if you have an RTX or GTX card, as it greatly speeds up transcription).

**`uv`** will automatically create an isolated virtual environment (`.venv`) and install all dependencies — your system Python is never modified.

---

## Using the System (Web Interface)

Once the installation has successfully finished, starting the system is very simple:

1. Open your terminal in the `src` folder.
2. Run the appropriate command for your platform:

| Platform | Command |
| :--- | :--- |
| **Windows** | Double-click **`run_webapp.bat`** or run it from the terminal |
| **Linux** | `chmod +x run_webapp.sh && ./run_webapp.sh` |

3. A tab will automatically open in your web browser.

### Application Workflow:
* **Context Database (Preprompt):** Add `.md` or `.txt` files to the `data/` folder. These will be your "database of truth". Within the web app, you can select which ones to apply for the analysis using a dropdown menu.
* **Upload Video:** Drag your `.mp4` video to the upload box in the left section.
* **Context Information:** Write a brief summary of who is speaking in the video. This helps the system identify speakers much better.
* **Start Analysis:** Click the main button. The system will transcribe (if not skipped), extract factual affirmations, and provide a verdict (**TRUE**, **FALSE**, or **NOT VERIFIABLE**) displayed as interactive results cards. You can click the time button to jump directly to that moment in the video.

---

## Uninstallation

To tear down the environment and dependencies, run the uninstaller for your platform:

| Platform | Command |
| :--- | :--- |
| **Windows** | Double-click **`uninstaller.bat`** |
| **Linux** | `chmod +x uninstaller.sh && ./uninstaller.sh` |

The script simply deletes the `.venv` folder that `uv` created. Your global Python installation is **never touched**. It will also ask if you wish to uninstall `FFmpeg`.

---

## Main Folder Structure

* `data/` : Directory where you should save your truth context files (.md or .txt).
* `modules/` : Logical and execution files.
* `results/` : This is where the final validated JSON report is saved.
* `tmp/` : Stores temporary files like raw transcriptions and affirmations before filtering.
* `video/` : Internal directory to host the uploaded video.
* `webapp.py` : GUI application powered by Streamlit.
* `main.py` : Pipeline orchestrator.
