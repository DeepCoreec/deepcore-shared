"""
Exportadores de datos a PDF y Excel para todos los programas DeepCore.
Requiere: reportlab, openpyxl
"""
import os
import subprocess
from pathlib import Path
from datetime import datetime


# ─── PDF ─────────────────────────────────────────────────────────────────────

def exportar_pdf(titulo: str, columnas: list[str], filas: list[list],
                 ruta_salida: str, empresa: str = "DeepCore") -> str:
    """
    Genera un PDF con tabla de datos.
    Retorna la ruta del archivo generado.
    """
    try:
        from reportlab.lib.pagesizes import A4, landscape
        from reportlab.lib import colors as rl_colors
        from reportlab.lib.units import cm
        from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.enums import TA_LEFT, TA_CENTER

        doc = SimpleDocTemplate(ruta_salida, pagesize=landscape(A4),
                                topMargin=1.5*cm, bottomMargin=1.5*cm,
                                leftMargin=1.5*cm, rightMargin=1.5*cm)
        styles = getSampleStyleSheet()
        story = []

        # Título
        style_title = ParagraphStyle("title", fontSize=16, fontName="Helvetica-Bold",
                                     textColor=rl_colors.HexColor("#10B981"),
                                     alignment=TA_LEFT, spaceAfter=4)
        story.append(Paragraph(titulo, style_title))

        style_sub = ParagraphStyle("sub", fontSize=9, fontName="Helvetica",
                                   textColor=rl_colors.HexColor("#94a3b8"),
                                   alignment=TA_LEFT, spaceAfter=12)
        story.append(Paragraph(
            f"{empresa} • Generado el {datetime.now().strftime('%d/%m/%Y %H:%M')}",
            style_sub
        ))

        # Tabla
        data = [columnas] + filas
        n_cols = len(columnas)
        col_width = (landscape(A4)[0] - 3*cm) / n_cols

        table = Table(data, colWidths=[col_width] * n_cols, repeatRows=1)
        table.setStyle(TableStyle([
            ("BACKGROUND",   (0, 0), (-1, 0),  rl_colors.HexColor("#0f172a")),
            ("TEXTCOLOR",    (0, 0), (-1, 0),  rl_colors.HexColor("#10B981")),
            ("FONTNAME",     (0, 0), (-1, 0),  "Helvetica-Bold"),
            ("FONTSIZE",     (0, 0), (-1, 0),  9),
            ("ALIGN",        (0, 0), (-1, 0),  "LEFT"),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [
                rl_colors.HexColor("#0a0f1e"), rl_colors.HexColor("#0f172a")
            ]),
            ("TEXTCOLOR",    (0, 1), (-1, -1), rl_colors.HexColor("#f8fafc")),
            ("FONTNAME",     (0, 1), (-1, -1), "Helvetica"),
            ("FONTSIZE",     (0, 1), (-1, -1), 8),
            ("ALIGN",        (0, 1), (-1, -1), "LEFT"),
            ("GRID",         (0, 0), (-1, -1), 0.5, rl_colors.HexColor("#1e293b")),
            ("LEFTPADDING",  (0, 0), (-1, -1), 6),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING",   (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING",(0, 0), (-1, -1), 5),
        ]))
        story.append(table)
        doc.build(story)
        return ruta_salida

    except ImportError:
        raise RuntimeError("Instala reportlab: pip install reportlab")


# ─── Excel ───────────────────────────────────────────────────────────────────

def exportar_excel(titulo: str, columnas: list[str], filas: list[list],
                   ruta_salida: str, empresa: str = "DeepCore") -> str:
    """
    Genera un archivo Excel .xlsx con tabla formateada.
    Retorna la ruta del archivo generado.
    """
    try:
        from openpyxl import Workbook
        from openpyxl.styles import (Font, Fill, PatternFill, Alignment,
                                     Border, Side, numbers)
        from openpyxl.utils import get_column_letter

        wb = Workbook()
        ws = wb.active
        ws.title = titulo[:30]

        # Encabezado del reporte
        ws.merge_cells("A1:Z1")
        ws["A1"] = f"{titulo} — {empresa}"
        ws["A1"].font = Font(name="Segoe UI", bold=True, size=14,
                             color="10B981")
        ws["A2"] = f"Generado: {datetime.now().strftime('%d/%m/%Y %H:%M')}"
        ws["A2"].font = Font(name="Segoe UI", size=9, color="94A3B8")
        ws.row_dimensions[1].height = 22
        ws.row_dimensions[2].height = 16

        start_row = 4

        # Cabecera de columnas
        hdr_fill = PatternFill("solid", fgColor="0F172A")
        hdr_font = Font(name="Segoe UI", bold=True, size=10, color="10B981")
        for col_idx, col_name in enumerate(columnas, 1):
            cell = ws.cell(row=start_row, column=col_idx, value=col_name)
            cell.fill = hdr_fill
            cell.font = hdr_font
            cell.alignment = Alignment(horizontal="left", vertical="center")
        ws.row_dimensions[start_row].height = 20

        # Filas de datos
        fill_a = PatternFill("solid", fgColor="0A0F1E")
        fill_b = PatternFill("solid", fgColor="0F172A")
        font_data = Font(name="Segoe UI", size=10, color="F8FAFC")

        for row_idx, fila in enumerate(filas, start_row + 1):
            fill = fill_a if (row_idx - start_row) % 2 == 0 else fill_b
            for col_idx, valor in enumerate(fila, 1):
                cell = ws.cell(row=row_idx, column=col_idx, value=valor)
                cell.fill = fill
                cell.font = font_data
                cell.alignment = Alignment(horizontal="left", vertical="center")

        # Autoajustar ancho de columnas
        for col_idx, col_name in enumerate(columnas, 1):
            max_len = max(
                len(col_name),
                *[len(str(fila[col_idx - 1])) for fila in filas if fila]
            ) if filas else len(col_name)
            ws.column_dimensions[get_column_letter(col_idx)].width = min(max_len + 4, 50)

        wb.save(ruta_salida)
        return ruta_salida

    except ImportError:
        raise RuntimeError("Instala openpyxl: pip install openpyxl")


def abrir_archivo(ruta: str):
    """Abre un archivo con la aplicación predeterminada del sistema."""
    try:
        os.startfile(ruta)
    except AttributeError:
        subprocess.run(["xdg-open", ruta])


def sugerir_ruta(nombre_base: str, extension: str, carpeta_base: str = None) -> str:
    """Genera una ruta sugerida para guardar archivos."""
    if not carpeta_base:
        carpeta_base = str(Path.home() / "Documents" / "DeepCore")
    Path(carpeta_base).mkdir(parents=True, exist_ok=True)
    fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
    nombre = f"{nombre_base}_{fecha}.{extension}"
    return str(Path(carpeta_base) / nombre)
