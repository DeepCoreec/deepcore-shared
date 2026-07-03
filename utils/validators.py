"""
Validadores específicos para Ecuador: RUC, cédula, email, teléfono.
"""
import re


def validar_cedula(cedula: str) -> bool:
    """Valida cédula ecuatoriana (10 dígitos, algoritmo módulo 10)."""
    cedula = cedula.strip().replace("-", "").replace(" ", "")
    if not re.fullmatch(r"\d{10}", cedula):
        return False
    provincia = int(cedula[:2])
    if not (1 <= provincia <= 24):
        return False
    tercer_digito = int(cedula[2])
    if tercer_digito >= 6:
        return False
    coef = [2, 1, 2, 1, 2, 1, 2, 1, 2]
    total = 0
    for i, c in enumerate(coef):
        val = int(cedula[i]) * c
        if val >= 10:
            val -= 9
        total += val
    residuo = total % 10
    verificador = 0 if residuo == 0 else 10 - residuo
    return verificador == int(cedula[9])


def validar_ruc_natural(ruc: str) -> bool:
    """Valida RUC de persona natural (cédula + 001)."""
    ruc = ruc.strip()
    if not re.fullmatch(r"\d{13}", ruc):
        return False
    if not ruc.endswith("001"):
        return False
    return validar_cedula(ruc[:10])


def validar_ruc_empresa(ruc: str) -> bool:
    """Valida RUC de sociedad privada (dígito 3 = 9, módulo 11)."""
    ruc = ruc.strip()
    if not re.fullmatch(r"\d{13}", ruc):
        return False
    provincia = int(ruc[:2])
    if not (1 <= provincia <= 24):
        return False
    if int(ruc[2]) != 9:
        return False
    coef = [4, 3, 2, 7, 6, 5, 4, 3, 2]
    total = sum(int(ruc[i]) * c for i, c in enumerate(coef))
    residuo = total % 11
    verificador = 0 if residuo == 0 else (1 if residuo == 1 else 11 - residuo)
    return verificador == int(ruc[9])


def validar_ruc_publico(ruc: str) -> bool:
    """Valida RUC de institución pública (dígito 3 = 6, módulo 11)."""
    ruc = ruc.strip()
    if not re.fullmatch(r"\d{13}", ruc):
        return False
    if int(ruc[2]) != 6:
        return False
    coef = [3, 2, 7, 6, 5, 4, 3, 2]
    total = sum(int(ruc[i]) * c for i, c in enumerate(coef))
    residuo = total % 11
    verificador = 0 if residuo == 0 else (1 if residuo == 1 else 11 - residuo)
    return verificador == int(ruc[8])


def validar_ruc(ruc: str) -> tuple[bool, str]:
    """
    Valida cualquier tipo de RUC ecuatoriano.
    Retorna (es_valido, tipo: 'natural'|'empresa'|'publico'|'consumidor').
    """
    ruc = ruc.strip()
    if ruc == "9999999999999":
        return True, "consumidor"
    if validar_ruc_natural(ruc):
        return True, "natural"
    if validar_ruc_empresa(ruc):
        return True, "empresa"
    if validar_ruc_publico(ruc):
        return True, "publico"
    return False, ""


def validar_email(email: str) -> bool:
    pattern = r"^[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}$"
    return bool(re.fullmatch(pattern, email.strip()))


def validar_telefono_ec(tel: str) -> bool:
    """Valida número de teléfono ecuatoriano (9 o 10 dígitos, comienza con 0)."""
    tel = re.sub(r"[\s\-\+\(\)]", "", tel)
    if tel.startswith("593"):
        tel = "0" + tel[3:]
    return bool(re.fullmatch(r"0\d{8,9}", tel))


def formatear_ruc(ruc: str) -> str:
    ruc = ruc.strip()
    return ruc if len(ruc) == 13 else ruc.ljust(13, "0")


def tipo_identificacion_sri(identificacion: str) -> str:
    """
    Retorna el código SRI del tipo de identificación.
    04 = RUC, 05 = Cédula, 06 = Pasaporte, 07 = Consumidor Final
    """
    ident = identificacion.strip()
    if ident == "9999999999999":
        return "07"
    ok, tipo = validar_ruc(ident)
    if ok:
        return "04"
    if validar_cedula(ident):
        return "05"
    return "06"
