from __future__ import annotations
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm
from reportlab.lib import colors
from .models import CalculationResult


def draw_pdf(result: CalculationResult, output_path: str) -> None:
    c = canvas.Canvas(output_path, pagesize=A4)
    width, height = A4

    margin = 1.5 * cm
    draw_w = width - 2 * margin
    draw_h = height - 5 * cm  # deixa espaço para legenda

    # escala: encaixar largura e altura
    scale_x = draw_w / result.total_length_cm
    scale_y = draw_h / result.total_height_cm
    scale = min(scale_x, scale_y)

    origin_x = margin
    origin_y = margin + 3 * cm

    # Título
    c.setFont("Helvetica-Bold", 14)
    c.drawString(margin, height - margin - 0.5 * cm, "DivPlanner - Diagrama de Divisória")
    c.setFont("Helvetica", 10)
    c.drawString(margin, height - margin - 1.2 * cm, f"Comprimento: {result.total_length_cm/100:.2f} m | Altura: {result.total_height_cm/100:.2f} m")

    # Moldura da área
    c.setStrokeColor(colors.grey)
    c.rect(origin_x - 2, origin_y - 2, result.total_length_cm * scale + 4, result.total_height_cm * scale + 4)

    # Desenho dos itens
    x = origin_x
    for it in result.items:
        w = it.width_cm * scale
        h = it.height_cm * scale
        if it.kind == "panel":
            c.setFillColor(colors.whitesmoke)
            c.setStrokeColor(colors.black)
            c.rect(x, origin_y, w, h, fill=1)
        else:
            # porta destacada
            c.setFillColor(colors.lightblue)
            c.setStrokeColor(colors.darkblue)
            c.rect(x, origin_y, w, h, fill=1)
            # indicação de batente/abertura (simplificado)
            c.setStrokeColor(colors.darkblue)
            c.line(x, origin_y, x, origin_y + h)
        # cota de largura no topo
        c.setFont("Helvetica", 7)
        c.setFillColor(colors.black)
        c.drawCentredString(x + w/2, origin_y + h + 4, f"{it.width_cm:.1f} cm")
        x += w

    # Desenho das janelas (como recortes dentro da parede)
    if result.windows_count > 0:
        c.setStrokeColor(colors.darkgreen)
        c.setFillColor(colors.lightgreen)
        for win in result.windows:
            wx = origin_x + win.x_center_cm * scale - (win.width_cm * scale) / 2
            wy = origin_y + win.sill_height_cm * scale
            ww = win.width_cm * scale
            wh = win.height_cm * scale
            # moldura da janela
            c.rect(wx, wy, ww, wh, fill=1)
            # cruzeta simples
            c.setStrokeColor(colors.green)
            c.line(wx, wy + wh/2, wx + ww, wy + wh/2)
            c.line(wx + ww/2, wy, wx + ww/2, wy + wh)
            # cota
            c.setFont("Helvetica", 7)
            c.setFillColor(colors.black)
            c.drawCentredString(wx + ww/2, wy + wh + 4, f"Janela {win.width_cm:.0f}x{win.height_cm:.0f} cm")

    # Legenda/BOM
    c.setFont("Helvetica-Bold", 12)
    c.drawString(margin, margin + 2.5 * cm, "Lista de Materiais (BOM)")

    c.setFont("Helvetica", 10)
    y = margin + 2.0 * cm
    c.drawString(margin, y, f"Painéis 120x210 cm: {result.panels_count}")
    y -= 14
    c.drawString(margin, y, f"Portas 82x210 cm: {result.doors_count}")
    y -= 14
    if result.windows_count > 0:
        c.drawString(margin, y, f"Janelas: {result.windows_count}")
        y -= 14
    if result.doors_count > 0:
        hw = result.hardware
        c.drawString(margin, y, "Ferragens por porta:")
        y -= 12
        c.setFont("Helvetica", 9)
        c.drawString(margin + 12, y, f"- 1 Requadro liso {hw.requadro_liso_altura_cm} cm")
        y -= 12
        c.drawString(margin + 12, y, f"- 1 Requadro furado {hw.requadro_furado_altura_cm} cm")
        y -= 12
        c.drawString(margin + 12, y, f"- 1 Requadro superior {hw.requadro_superior_largura_cm} cm")
        y -= 12
        c.drawString(margin + 12, y, f"- 1 Requadro inferior {hw.requadro_inferior_largura_cm} cm")
        y -= 12
        c.drawString(margin + 12, y, f"- 2 Batentes laterais {hw.batente_lado_altura_cm} cm")
        y -= 12
        c.drawString(margin + 12, y, f"- 1 Batente superior {hw.batente_superior_largura_cm} cm")
        y -= 12
        c.drawString(margin + 12, y, f"- 1 Fechadura {hw.fechadura_cm} cm")
        y -= 12
        c.drawString(margin + 12, y, f"- {hw.dobradicas_qtd} Dobradiças {hw.dobradica_altura_cm} x {hw.dobradica_largura_cm} cm")

    c.showPage()
    c.save()
