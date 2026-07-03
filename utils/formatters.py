"""
Formateadores de datos para el contexto ecuatoriano.
"""
from datetime import date, datetime
from decimal import Decimal


def fmt_moneda(valor, decimales: int = 2) -> str:
    """$1.234,56"""
    try:
        v = float(valor)
        entero = int(v)
        dec = abs(v - entero)
        entero_fmt = f"{entero:,}".replace(",", ".")
        dec_fmt = f"{dec:.{decimales}f}"[1:]   # ".56"
        return f"${entero_fmt}{dec_fmt}"
    except (ValueError, TypeError):
        return "$0.00"


def fmt_numero(valor, decimales: int = 2) -> str:
    """1.234,56 (sin símbolo)"""
    try:
        v = round(float(valor), decimales)
        return f"{v:,.{decimales}f}"
    except (ValueError, TypeError):
        return "0.00"


def fmt_fecha(fecha) -> str:
    """DD/MM/AAAA para Ecuador."""
    if isinstance(fecha, (date, datetime)):
        return fecha.strftime("%d/%m/%Y")
    if isinstance(fecha, str) and fecha:
        for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
            try:
                return datetime.strptime(fecha, fmt).strftime("%d/%m/%Y")
            except ValueError:
                continue
    return ""


def fmt_fecha_iso(fecha) -> str:
    """AAAA-MM-DD para SQLite."""
    if isinstance(fecha, datetime):
        return fecha.strftime("%Y-%m-%d")
    if isinstance(fecha, date):
        return fecha.isoformat()
    if isinstance(fecha, str) and fecha:
        for fmt in ("%d/%m/%Y", "%Y-%m-%d", "%d-%m-%Y"):
            try:
                return datetime.strptime(fecha, fmt).strftime("%Y-%m-%d")
            except ValueError:
                continue
    return date.today().isoformat()


def fmt_fecha_sri(fecha) -> str:
    """ddmmaaaa — formato clave de acceso SRI."""
    if isinstance(fecha, (date, datetime)):
        return fecha.strftime("%d%m%Y")
    return datetime.now().strftime("%d%m%Y")


def fmt_fecha_display_sri(fecha) -> str:
    """dd/mm/aaaa — formato display en RIDE SRI."""
    if isinstance(fecha, (date, datetime)):
        return fecha.strftime("%d/%m/%Y")
    return datetime.now().strftime("%d/%m/%Y")


def fmt_secuencial(numero: int) -> str:
    """000000001 — formato secuencial SRI (9 dígitos)."""
    return str(numero).zfill(9)


def fmt_cedula(cedula: str) -> str:
    """Limpia y formatea cédula."""
    return cedula.strip().replace("-", "").replace(" ", "")


def parse_moneda(texto: str) -> float:
    """Convierte '$1.234,56' o '1234.56' a float."""
    if not texto:
        return 0.0
    clean = texto.replace("$", "").replace(" ", "")
    # Detectar formato ecuatoriano: punto=miles, coma=decimal
    if "," in clean and "." in clean:
        if clean.index(".") < clean.index(","):
            clean = clean.replace(".", "").replace(",", ".")
        else:
            clean = clean.replace(",", "")
    elif "," in clean:
        clean = clean.replace(",", ".")
    try:
        return float(clean)
    except ValueError:
        return 0.0


def truncar(texto: str, max_len: int, sufijo: str = "…") -> str:
    if len(texto) <= max_len:
        return texto
    return texto[:max_len - len(sufijo)] + sufijo


def nombre_completo(nombre: str, apellido: str) -> str:
    return f"{nombre} {apellido}".strip()


def iniciales(nombre: str) -> str:
    partes = nombre.split()
    return "".join(p[0].upper() for p in partes if p)[:2]
