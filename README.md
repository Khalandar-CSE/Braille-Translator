# Text & Voice → Braille (Flask + Tailwind)

## Features
- Text to Braille conversion (type and convert)
- Live Voice to Braille using the browser's Web Speech API (Chrome/Edge recommended)
- Download Braille as a PDF
- Modern UI using Tailwind CSS (CDN)

## Quick Start (Windows / PowerShell)
1. Extract this folder.
2. Open PowerShell in the project folder.
3. Create & activate a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
4. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
5. Run the app:
   ```powershell
   python app.py
   ```
6. Open your browser: `http://127.0.0.1:5000/` and test the app. Use Chrome for best voice support.

## Notes
- For best PDF braille rendering, place a braille-capable TTF file in `fonts/DejaVuSans.ttf` (DejaVu supports many unicode symbols). If present it will be used automatically.
- The voice feature uses the browser's Web Speech API and does not send audio to the server — speech is transcribed locally in the browser and the transcription is sent to the Flask server for conversion.
- This project is a starting point — you can extend the Braille mapping to Grade-2 rules, add language support, and improve PDF layout.
