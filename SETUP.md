# Python Setup Guide

## Problem Solved
Python was installed but not in your system PATH. This has been fixed for the current session.

## Quick Start

### Option 1: Use Python directly (Current Session)
Python is now available in your current PowerShell session. You can use:
```powershell
python --version
python -m pip install -r requirements.txt
```

### Option 2: Permanently Add Python to PATH
Run the setup script to add Python to your PATH permanently:
```powershell
.\setup_python_path.ps1
```
**Note:** You'll need to restart your terminal after running this script.

### Option 3: Manual PATH Setup
1. Press `Win + X` and select "System"
2. Click "Advanced system settings"
3. Click "Environment Variables"
4. Under "User variables", select "Path" and click "Edit"
5. Click "New" and add:
   - `C:\Users\garga\AppData\Local\Programs\Python\Python312`
   - `C:\Users\garga\AppData\Local\Programs\Python\Python312\Scripts`
6. Click "OK" on all dialogs
7. Restart your terminal

## Virtual Environment

A virtual environment has been created in the `venv` folder.

### Activate Virtual Environment

**PowerShell:**
```powershell
venv\Scripts\Activate.ps1
```

If you get an execution policy error, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Command Prompt:**
```cmd
venv\Scripts\activate.bat
```

### Install Dependencies
```powershell
python -m pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

### Run the Pipeline
```powershell
python run.py --file test.jpg
python run.py --all
```

## Current Python Location
- **Python Path:** `C:\Users\garga\AppData\Local\Programs\Python\Python312\python.exe`
- **Version:** Python 3.12.3

