# 📘 Teams Meeting Transcription & MOM Generator (Local AI System)

A fully **local, offline, privacy-preserving** AI solution for processing Microsoft Teams recordings and generating:

- ✔️ Clean & formatted transcript  
- ✔️ Executive Summary  
- ✔️ Minutes of Meeting (MOM)  
- ✔️ Audio extraction (MP4 → WAV)  
- ✔️ 100% offline, no cloud required  

This system uses:

- **Faster-Whisper** for high-speed transcription  
- **Ollama LLM** (Llama3 or Mistral) for formatting, summarization, and MOM creation  
- **FFmpeg** for audio extraction  
- **FastAPI** for API usage via Swagger/Postman  

No external AI API.  
Nothing leaves your machine.  
100% private.

---

# 🏗 Project Overview

Upload a Teams `.mp4` recording, and the system will automatically generate:

| Output | Description |
|--------|-------------|
| `*_transcript.txt` | Clean & structured meeting transcript |
| `*_summary.txt` | Executive summary with highlights |
| `*_mom.txt` | Professional, structured Minutes of Meeting |

---

# 📁 Folder Structure

```
teams-transcriber/
│
├── api/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── services/
│   │   │   ├── audio_extractor.py
│   │   │   ├── whisper_transcriber.py
│   │   │   ├── ollama_formatter.py
│   │   │   ├── summarizer.py
│   │   │   ├── mom_generator.py
│   │   │   └── transcript_pipeline.py
│   ├── requirements.txt
│
├── recordings/        # Input .mp4 files
├── transcripts/       # Output artifacts
├── install.ps1        # Windows auto-installer
└── README.md
```

---

# 🛠 Requirements

Ensure your system has:

### ✔ Windows 11  
### ✔ Python 3.10+  
### ✔ FFmpeg  
### ✔ Faster-Whisper  
### ✔ Ollama  
### ✔ Llama3 model (via Ollama)  
### ✔ Virtual Environment  

To simplify installation, use the automated PowerShell script.

---

# ⚡ Automated Setup (Windows 11 PowerShell Script)

A complete setup script is included:  
`install.ps1`

This script installs:

- Chocolatey  
- Git  
- Python 3.12  
- FFmpeg  
- Ollama  
- Llama3 model  
- Faster-Whisper  
- PyTorch  
- FastAPI + Uvicorn  
- All required Python packages  
- Creates `venv`  
- Creates `recordings/` & `transcripts/` folders  

---

### ▶ Step 1 — Run PowerShell as Administrator

From Start Menu → **PowerShell (Run as Admin)**

---

### ▶ Step 2 — Run Installer

```powershell
Set-ExecutionPolicy Bypass -Scope Process -Force
.\install.ps1
```

---

### ▶ Step 3 — Activate Python Environment

```powershell
.\venv\Scripts\Activate.ps1
```

---

### ▶ Step 4 — Start FastAPI Server

```powershell
uvicorn app.main:app --reload --port 9000
```

---

### ▶ Step 5 — Open Swagger UI

👉 http://localhost:9000/docs

Use the **`POST /upload-meeting/`** endpoint.

Upload your `.mp4` Teams recording.  
The system will generate:

- Transcript  
- Summary  
- MOM  

All saved in:  
`/transcripts`

---

# 🎧 Processing Pipeline (How It Works)

1. **Audio Extraction (FFmpeg)**  
   Converts `.mp4 → .wav (16kHz mono)`

2. **Speech-to-Text (Faster-Whisper)**  
   High-speed STT using quantized model

3. **Transcript Formatting (Ollama)**  
   Automatic cleanup, structure, readability

4. **Summary Generation (Ollama)**  
   Executive summary + highlights

5. **Minutes of Meeting (Ollama)**  
   Professional corporate format

---

# 📄 Sample Outputs

### Transcript (`*_transcript.txt`)

```
Speaker 1: Let's begin the Q4 planning discussion...
Speaker 2: Revenue grew by 12% this quarter...
```

---

### Summary (`*_summary.txt`)

```
The meeting focused on Q4 performance, budget alignment, and resource allocation.
Key highlights:
- 12% revenue increase
- Marketing spend requires revisions
- Engineering team capacity constraints identified
```

---

### MOM (`*_mom.txt`)

```
Meeting Title: Q4 Strategy Discussion
Date: 2025-11-26

Participants:
- Amit
- Sarah
- John

Agenda:
- Revenue performance review
- Budget alignment

Key Decisions:
- Increase marketing budget by 10%
- Add 2 engineering hires

Action Items:
- Sarah → Update forecast (Due Friday)
- John → Vendor contract review
```

---

# ⏱ Performance Benchmarks

| Mode | Time (3 min recording) |
|------|-------------------------|
| Docker | 20–25 min (slow CPU container) |
| Native Whisper | 5–8 min |
| **Faster-Whisper (Recommended)** | **2–4 min** |
| GPU Acceleration | 30–60 sec |

---

# 🔧 Config & Settings

`api/app/config.py`:

```python
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3:8b-instruct-q4_K_M"

WHISPER_MODEL = "base"

RECORDINGS_DIR = "recordings"
TRANSCRIPTS_DIR = "transcripts"
```

---

# 🧪 Testing Options

### ✔ Swagger UI  
👉 http://localhost:9000/docs

### ✔ Postman  

```
POST http://localhost:9000/upload-meeting/
form-data:
  file = <your recording.mp4>
```

---

# 🔒 Security

- 100% offline, air-gapped friendly  
- No data ever leaves the user’s device  
- Suitable for enterprise / confidential meetings  

---

# 🚧 Future Enhancements

- OneDrive auto-detection (MS Graph)
- Windows Service auto-processing
- GUI Desktop App (WPF/PySide)
- Speaker diarization (pyannote)
- PDF / DOCX export
- Vector search on past meetings
- Chat-with-meeting-agent

---