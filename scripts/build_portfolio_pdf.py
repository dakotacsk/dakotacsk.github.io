"""Build the concise, two-page portfolio using local project assets.

Run with Python containing reportlab and Pillow. Content is grounded in the
supplied December 2026 resume and the existing Kyber and NFI case studies.
"""

from io import BytesIO
from pathlib import Path

from PIL import Image
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output/pdf/Dakota_Chang_Portfolio.pdf"
FONT_DIR = Path("/System/Library/Fonts/Supplemental")
pdfmetrics.registerFont(TTFont("Portfolio", str(FONT_DIR / "Arial.ttf")))
pdfmetrics.registerFont(TTFont("PortfolioBold", str(FONT_DIR / "Arial Bold.ttf")))
pdfmetrics.registerFontFamily("Portfolio", normal="Portfolio", bold="PortfolioBold")

W, H = 612, 792
M = 44
INK = HexColor("#183D32")
BODY = HexColor("#33463E")
MUTED = HexColor("#647269")
PAPER = HexColor("#FAF9F4")
PALE = HexColor("#E9EFE5")
LINE = HexColor("#CCD5C8")
ORANGE = HexColor("#B9502A")
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
c = canvas.Canvas(str(OUTPUT), pagesize=(W, H), pageCompression=1)
c.setTitle("Dakota Chang | Selected Work")
c.setAuthor("Dakota Chang")
c.setSubject("A short portfolio. Full project stories at https://dakotacsk.com")


def text(value, x, top, size=11, bold=False, color=INK):
    c.setFillColor(color)
    c.setFont("PortfolioBold" if bold else "Portfolio", size)
    c.drawString(x, H - top - size, value)


def para(value, x, top, width, size=10.8, leading=15, max_height=150, color=BODY):
    style = ParagraphStyle("body", fontName="Portfolio", fontSize=size,
                           leading=leading, textColor=color)
    p = Paragraph(value, style)
    _, height = p.wrap(width, H)
    if height > max_height:
        raise ValueError(f"Text exceeds its layout: {height} > {max_height}: {value}")
    p.drawOn(c, x, H - top - height)
    return top + height


def rule(top):
    c.setStrokeColor(LINE)
    c.setLineWidth(.6)
    c.line(M, H - top, W - M, H - top)


def link(label, url, x, top, size=10):
    text(label, x, top, size, bold=True)
    width = pdfmetrics.stringWidth(label, "PortfolioBold", size)
    c.linkURL(url, (x, H - top - size - 3, x + width, H - top + 2), relative=0)


def picture(path, x, top, width, height):
    im = Image.open(ROOT / path).convert("RGB")
    im.thumbnail((1200, 800), Image.Resampling.LANCZOS)
    raw = BytesIO()
    im.save(raw, format="JPEG", quality=90, optimize=True)
    raw.seek(0)
    c.setFillColor(PALE)
    c.roundRect(x, H - top - height, width, height, 7, fill=1, stroke=0)
    c.drawImage(ImageReader(raw), x + 6, H - top - height + 6,
                width - 12, height - 12, preserveAspectRatio=True,
                anchor="c", mask="auto")


def base(page):
    c.setFillColor(PAPER)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    rule(744)
    link("dakotacsk.com", "https://dakotacsk.com/", M, 756, 9)
    text("SELECTED WORK  /  DEC 2026", 220, 756, 8, color=MUTED)
    text(f"0{page} / 02", 528, 756, 8, color=MUTED)


base(1)
text("PORTFOLIO / SELECTED WORK", M, 33, 9, bold=True, color=ORANGE)
text("Dakota Chang", M, 54, 37, bold=True)
text("AI systems, thoughtful software, and ideas made tangible.", M, 103, 12)
text("Olin College of Engineering '27  /  CTO & Co-Founder, Nuggy", M, 123, 9.5, color=MUTED)

# The primary invitation is deliberately on page one, above any project.
c.setFillColor(INK)
c.roundRect(M, H - 247, W - 2*M, 91, 9, fill=1, stroke=0)
text("THIS IS THE SHORT VERSION.", M + 18, 168, 9, bold=True, color=HexColor("#D5E6C5"))
text("Get a better look at dakotacsk.com", M + 18, 188, 22, bold=True, color=PAPER)
text("Full project stories, demos and screenshots.", M + 18, 222, 10.5, color=PAPER)
c.linkURL("https://dakotacsk.com/", (M, H - 247, W - M, H - 156), relative=0)

text("01", M, 271, 11, bold=True, color=ORANGE)
text("Nuggy", M + 29, 266, 23, bold=True)
text("CTO & CO-FOUNDER  /  AI FOR RETAIL", M, 300, 8.5, bold=True, color=MUTED)
para("I build AI-powered pricing tools for cannabis retail and a text-based agent "
     "used by <b>100+ people</b>. I developed the agent with LangChain, SendBlue, "
     "Anthropic's API, and custom skills and harness.", M, 321, 337, max_height=65)
text("100+", 416, 318, 26, bold=True)
text("agent users", 416, 351, 10, color=MUTED)
text("5-figure ARR", 416, 373, 17, bold=True)
text("within 2 months of launch", 416, 396, 8.2, color=MUTED)
link("Product: nuggy.io", "https://nuggy.io", M, 395)
rule(430)

text("02", M, 452, 11, bold=True, color=ORANGE)
text("Kyber", M + 29, 447, 23, bold=True)
text("MAC APP DEVELOPMENT  /  FALL 2026", M, 481, 8.5, bold=True, color=MUTED)
picture("img/kyber/four-outputs.webp", M, 509, 252, 163)
para("Shared listening, with a setup for each listener. I developed the native "
     "Mac prototype in <b>Swift and SwiftUI</b>, using the open-source SyncForge audio engine.",
     315, 509, 253, max_height=76)
para("Two to four audio outputs, individual volume and timing, tap calibration, "
     "and saved setups. Our team's two hearing aid user sessions informed the next iteration.",
     315, 594, 253, max_height=76)
text("Prototype screen / broader compatibility still needs validation.", M, 681, 8, color=MUTED)
link("Read the semester story", "https://dakotacsk.com/kyber.html", 315, 687, 9.5)
c.showPage()

base(2)
text("DAKOTA CHANG / SELECTED WORK", M, 33, 9, bold=True, color=ORANGE)
text("From prototypes to production.", M, 56, 27, bold=True)

text("03", M, 110, 11, bold=True, color=ORANGE)
text("NFI AI Agent", M + 29, 106, 21, bold=True)
text("CUSTOM GPT DESIGN & TESTING  /  SPRING 2026", M, 137, 8.5, bold=True, color=MUTED)
picture("img/nfi/agent.webp", M, 163, 252, 161)
para("I turned our consulting team's manufacturing research into a custom GPT "
     "for <b>Nameplates for Industry</b>: prospect research, outreach angles and visual product concepts.",
     315, 163, 253, max_height=80)
para("I built its instructions and knowledge base, then refined outputs through account tests. "
     "NFI offered me an internship to continue developing the agent.",
     315, 247, 253, max_height=80)
text("The NFI Opportunity / Prototype Agent.", M, 331, 8, color=MUTED)
link("See the agent & project story", "https://dakotacsk.com/nfi.html", 315, 333, 9.5)
rule(363)

text("04", M, 383, 11, bold=True, color=ORANGE)
text("OCR & Studio Assistant", M + 29, 379, 21, bold=True)
text("R&D MACHINE LEARNING ENGINEER  /  INDICO DATA  /  2025", M, 410, 8.5, bold=True, color=MUTED)
para("I built a DSPy OCR inference pipeline that reduced prompt-training spending by <b>12%</b> "
     "and time requirements by <b>30%</b> while maintaining F1 accuracy. I also launched an LLM "
     "prompt-feedback assistant, handling Kubernetes deployment, routing and service orchestration.",
     M, 431, W - 2*M, max_height=65)
rule(509)

text("05 / COMPUTER VISION", M, 532, 8.5, bold=True, color=ORANGE)
text("Pest detection", M, 551, 18, bold=True)
para("As the sole ML engineer at Barn Owls Technology, I trained a YOLOv11 model "
     "with <b>90%+ accuracy</b> across three crop-pest types. I deployed the Docker/AWS "
     "service across <b>14 farms</b>, with PostgreSQL and REST endpoints.",
     M, 581, 245, size=10.3, leading=14.5, max_height=103)

text("06 / ML RESEARCH", 323, 532, 8.5, bold=True, color=ORANGE)
text("HVAC optimization", 323, 551, 18, bold=True)
para("At Olin RL Lab, I built an ensemble pipeline combining offline reinforcement learning, "
     "a variational autoencoder, gradient-boosted regression and an LSTM to optimize building "
     "HVAC set-points, integrated into Python microservices.",
     323, 581, 245, size=10.3, leading=14.5, max_height=103)

link("More work: GunPla Materials, research & creative projects", "https://dakotacsk.com/", M, 698, 9)
link("dakotacsk@gmail.com", "mailto:dakotacsk@gmail.com", M, 717, 9)
link("github.com/dakotacsk", "https://github.com/dakotacsk", 323, 717, 9)
c.save()
print(OUTPUT)
print(f"{OUTPUT.stat().st_size:,} bytes")
