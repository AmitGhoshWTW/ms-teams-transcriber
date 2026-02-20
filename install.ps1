# ================================
# TEAMS TRANSCRIPTION SETUP SCRIPT
# Windows 11 Automation Installer
# ================================

Write-Host "====================================="
Write-Host " Installing Teams Transcription System"
Write-Host "=====================================" -ForegroundColor Green

# -------------------------------------------------------------
# 1. Install Chocolatey (Windows Package Manager)
# -------------------------------------------------------------
if (-Not (Get-Command choco -ErrorAction SilentlyContinue)) {
    Write-Host "Installing Chocolatey..." -ForegroundColor Yellow
    
    Set-ExecutionPolicy Bypass -Scope Process -Force
    [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072
    Invoke-Expression ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))

} else {
    Write-Host "Chocolatey already installed."
}

# -------------------------------------------------------------
# 2. Install Git
# -------------------------------------------------------------
Write-Host "Installing Git..." -ForegroundColor Yellow
choco install git -y

# -------------------------------------------------------------
# 3. Install Python 3.10+
# -------------------------------------------------------------
Write-Host "Installing Python 3.12..." -ForegroundColor Yellow
choco install python --version=3.12 -y

# Add Python to PATH if needed
$env:Path += ";C:\Python312;C:\Python312\Scripts"

# -------------------------------------------------------------
# 4. Install FFmpeg
# -------------------------------------------------------------
Write-Host "Installing FFmpeg..." -ForegroundColor Yellow
choco install ffmpeg -y

# -------------------------------------------------------------
# 5. Install Ollama (Local LLM Engine)
# -------------------------------------------------------------
Write-Host "Installing Ollama..." -ForegroundColor Yellow
choco install ollama -y

# -------------------------------------------------------------
# 6. Pull Llama3 Model
# -------------------------------------------------------------
Write-Host "Downloading Ollama model (llama3:8b)..." -ForegroundColor Yellow
ollama pull llama3:8b

# Recommended faster model
ollama pull llama3:8b-instruct-q4_K_M

# -------------------------------------------------------------
# 7. Create Python Virtual Environment
# -------------------------------------------------------------
Write-Host "Creating Python Virtual Environment..." -ForegroundColor Yellow
python -m venv venv

# Activate venv
Write-Host "Activating virtual environment..."
& ".\venv\Scripts\Activate.ps1"

# -------------------------------------------------------------
# 8. Upgrade pip
# -------------------------------------------------------------
pip install --upgrade pip

# -------------------------------------------------------------
# 9. Install Faster-Whisper + Python Dependencies
# -------------------------------------------------------------
Write-Host "Installing Faster-Whisper & Python packages..." -ForegroundColor Yellow

pip install faster-whisper
pip install ffmpeg-python
pip install requests
pip install python-multipart
pip install fastapi
pip install uvicorn

# -------------------------------------------------------------
# 10. Install Torch CPU (Windows)
# -------------------------------------------------------------
Write-Host "Installing PyTorch (CPU version)..." -ForegroundColor Yellow
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# -------------------------------------------------------------
# 11. Create Required Folders
# -------------------------------------------------------------
Write-Host "Creating recordings/ and transcripts/ folders..."
mkdir recordings -ErrorAction SilentlyContinue
mkdir transcripts -ErrorAction SilentlyContinue

# -------------------------------------------------------------
# 12. Final Verification Output
# -------------------------------------------------------------

Write-Host "`n====================================="
Write-Host " Setup Completed Successfully!"
Write-Host "=====================================" -ForegroundColor Green

Write-Host "`nInstalled Versions:"
Write-Host "Python:" (python --version)
Write-Host "FFmpeg:" (ffmpeg -version | Select-String "ffmpeg")
Write-Host "Ollama:" (ollama --version)

Write-Host "`nNext steps:" -ForegroundColor Yellow
Write-Host "1. Activate the virtual environment:"
Write-Host "   .\venv\Scripts\Activate.ps1"
Write-Host "2. Start the transcription API:"
Write-Host "   uvicorn app.main:app --reload --port 9000"
Write-Host "3. Open Swagger UI:"
Write-Host "   http://localhost:9000/docs"