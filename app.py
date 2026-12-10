from flask import Flask, render_template, request, jsonify, send_file, redirect, url_for
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
import os, io, time

app = Flask(__name__)

# Try register DejaVuSans if present in fonts, otherwise use Helvetica
FONT_PATH = os.path.join(os.path.dirname(__file__), "fonts", "DejaVuSans.ttf")
FONT_NAME = "DejaVuSans"
if os.path.exists(FONT_PATH):
    try:
        pdfmetrics.registerFont(TTFont(FONT_NAME, FONT_PATH))
    except Exception as e:
        FONT_NAME = "Helvetica"
else:
    FONT_NAME = "Helvetica"

# Basic latin to braille mapping (grade-1 simple mapping)
BRAILLE_MAP = {
    'a':'⠁','b':'⠃','c':'⠉','d':'⠙','e':'⠑','f':'⠋','g':'⠛','h':'⠓',
    'i':'⠊','j':'⠚','k':'⠅','l':'⠇','m':'⠍','n':'⠝','o':'⠕','p':'⠏',
    'q':'⠟','r':'⠗','s':'⠎','t':'⠞','u':'⠥','v':'⠧','w':'⠺','x':'⠭',
    'y':'⠽','z':'⠵',
    '0':'0','1':'1','2':'2','3':'3','4':'4','5':'5','6':'6','7':'7','8':'8','9':'9',
    ' ':' ','.':'⠲',',':'⠂','?':'⠦','!':'⠖',';':'⠆',':':'⠒','-':'⠤',"'":"⠄",'"':'⠶','/':'⠌','\\':'\\'
}

def text_to_braille(text):
    out = []
    for ch in text:
        lower = ch.lower()
        out.append(BRAILLE_MAP.get(lower, ch))
    return ''.join(out)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/convert_text", methods=["POST"])
def convert_text():
    text = request.form.get("text_input", "")
    braille = text_to_braille(text)
    return render_template("result.html", original=text, braille=braille)

@app.route("/convert_voice", methods=["POST"])
def convert_voice():
    data = request.get_json() or {}
    text = data.get("text", "")
    braille = text_to_braille(text)
    return jsonify({"braille": braille, "original": text})

@app.route("/download_pdf", methods=["POST"])
def download_pdf():
    braille_text = request.form.get("braille_text", "")
    title = request.form.get("title", "braille")
    timestamp = int(time.time())
    filename = f"{title}_{timestamp}.pdf"
    out_path = os.path.join("outputs", filename)

    # create PDF
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    c.setFont(FONT_NAME, 14)
    x = 40
    y = height - 60
    # wrap text simple
    lines = []
    line = ""
    for ch in braille_text:
        if len(line) >= 90:
            lines.append(line)
            line = ""
        line += ch
    if line:
        lines.append(line)
    for ln in lines:
        c.drawString(x, y, ln)
        y -= 18
        if y < 60:
            c.showPage()
            c.setFont(FONT_NAME, 14)
            y = height - 60
    c.save()
    buffer.seek(0)
    # save to outputs for user's convenience
    with open(out_path, "wb") as f:
        f.write(buffer.getbuffer())
    buffer.seek(0)
    return send_file(buffer, as_attachment=True, download_name=filename, mimetype="application/pdf")

if __name__ == "__main__":
    app.run(debug=True)
