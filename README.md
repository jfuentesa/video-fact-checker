# Automatic Video Fact-Checking System

This project is an AI tool designed to extract factual affirmations from a video (via speech recognition) and automatically verify them against a documented knowledge base (local text files).

It uses **Whisper** (by OpenAI) for offline audio transcription and **Google Gemini (GenAI)** for data extraction and verification.

---

## Prerequisites

Before you begin, ensure you have the following installed on your operating system:

1. **Python 3.9 or higher:** [Download Python](https://www.python.org/downloads/) (Make sure to check "Add Python to PATH" during installation).
2. **Git:** [Download Git](https://git-scm.com/downloads) (To clone the repository).
3. **A Google Gemini API KEY:** It's free and can be obtained from [Google AI Studio](https://aistudio.google.com/app/apikey).

---

## Installation and Setup

Follow these steps to get the system running on **Windows**:

### 1. Clone the repository
Open your console or terminal and clone the project to your local machine:
```bash
git clone <REPOSITORY_URL>
cd <REPOSITORY_FOLDER>/src
```

### 2. Configure the API Key
The system needs to connect to the Google Gemini API to function.
1. In the `src` folder, create a new file named exactly `.env`.
2. Open it with Notepad or any text editor and add the following line, replacing `YOUR_KEY_HERE` with the actual key you obtained from Google AI Studio:
```env
GEMINI_API_KEY=YOUR_KEY_HERE
```
3. Save and close the file.

### 3. Install system and Python dependencies
We have prepared an automatic installer for Windows that will configure everything for you (FFmpeg, Whisper, PyTorch, Streamlit, etc.):

1. Double-click the file **`installer.bat`**.
2. Follow the on-screen instructions. You will be asked if you have an NVIDIA graphics card to install the GPU-accelerated version (recommended if you have an RTX or GTX card, as it speeds up transcription significantly).
3. Wait for it to finish. The entire process will take several minutes depending on your internet speed.

---

## Using the System (Web Interface)

Once the installation has successfully finished, starting the system is very simple:

1. Open your terminal in the `src` folder.
2. Run the following command to start the graphical interface:
```bash
run_webapp.bat
```
3. A tab will automatically open in your web browser.

### Application Workflow:
* **Context Database (Preprompt):** Add `.md` or `.txt` files to the `data/` folder. These will be your "database of truth". Within the web app, you can select which ones to apply for the analysis using a dropdown menu.
* **Upload Video:** Drag your `.mp4` video to the upload box in the left section.
* **Context Information:** Write a brief summary of who is speaking in the video. This helps the system identify speakers much better.
* **Start Analysis:** Click the main button. The system will transcribe (if not skipped), extract factual affirmations, and provide a verdict (**TRUE**, **FALSE**, or **NOT VERIFIABLE**) displayed as interactive results cards. You can click the time button to jump directly to that moment in the video.

---

## Uninstallation

If you need to tear down the environment and dependencies:
* Double-click **`uninstaller.bat`**.
* The script will automatically remove AI libraries. It will also ask if you wish to uninstall the generic video tool `FFmpeg` from your machine.

---

## Main Folder Structure

* `data/` : Directory where you should save your truth context files (.md or .txt).
* `modules/` : Logical and execution files.
* `results/` : This is where the final validated JSON report is saved.
* `tmp/` : Stores temporary files like raw transcriptions and affirmations before filtering.
* `video/` : Internal directory to host the uploaded video.
* `webapp.py` : GUI application powered by Streamlit.
* `main.py` : Pipeline orchestrator.
