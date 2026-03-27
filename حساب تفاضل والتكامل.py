import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
import arabic_reshaper
from bidi.algorithm import get_display

file_name = "كتاب_التكامل.pdf"
c = canvas.Canvas(file_name, pagesize=A4)
width, height = A4

pdfmetrics.registerFont(TTFont("Amiri", "Amiri-Regular.ttf"))

def draw_arabic(text, x, y, size=16, color="#000000"):
    reshaped = arabic_reshaper.reshape(text)
    bidi_text = get_display(reshaped)
    c.setFont("Amiri", size)
    c.setFillColor(HexColor(color))
    c.drawString(x, y, bidi_text)

# ===== الصفحة الأولى (غلاف) =====
c.setFillColor(HexColor("#E3F2FD"))
c.rect(0, 0, width, height, fill=1)

draw_arabic("التكامل المحدود وغير المحدود", 120, height-200, 28, "#0D47A1")
draw_arabic("إعداد المهندس جهاد أبو عرام", 150, height-260, 18, "#1A237E")

c.showPage()

# ===== الصفحة الثانية (محتوى) =====
c.setFillColor(HexColor("#FFFFFF"))
c.rect(0, 0, width, height, fill=1)

draw_arabic("الدرس الأول: التكامل غير المحدود", 80, height-100, 22, "#2E7D32")
draw_arabic("التكامل هو معكوس المشتقة.", 80, height-160, 16, "#000000")

c.save()
os.startfile(file_name)
