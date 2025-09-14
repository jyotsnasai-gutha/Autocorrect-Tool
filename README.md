Autocorrect Tool (Tkinter + TextBlob)

A simple desktop GUI application that autocorrects text using TextBlob and a Tkinter frontend.

What this repo contains

main.py — your Tkinter app (the code you provided).

README.md — this file (instructions & steps to upload to GitHub).

requirements.txt — list of Python dependencies (example included below).

.gitignore — recommended ignores for Python projects.

images/ — (optional) folder to store screenshots for the README.

Quick description

The app opens a small window with two input fields: one for the (possibly misspelled) text and one to display the corrected text. It uses textblob's TextBlob.correct() method to suggest corrections.

Prerequisites

Python 3.8 or newer (Python 3.10/3.11 recommended).

pip available.

On Linux, you may need the system tkinter package (e.g. python3-tk on Debian/Ubuntu).

Example requirements.txt
textblob==0.17.1
# (tkinter is part of the Python stdlib; do not list it here)


You can omit the version pin if you prefer to install the latest:
pip install textblob

Installation (step-by-step)
# 1. Create project folder
mkdir autocorrect-tkinter
cd autocorrect-tkinter

# 2. Create a virtual environment
python -m venv venv
# Activate:
# Linux/macOS
source venv/bin/activate
# Windows PowerShell
venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt

# 4. Download corpora for TextBlob
python -m textblob.download_corpora



