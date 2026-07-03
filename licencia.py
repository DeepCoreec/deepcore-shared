"""
Sistema de licencias universal DeepCore.
Validación contra servidor Railway + caché local cifrada.
"""
import os
import json
import hashlib
import hmac
import time
import urllib.request
import urllib.error
from pathlib import Path


SERVIDOR = "https://alisson-voz-server-production.up.railway.app"
CACHE_TTL = 86400          # 24 horas en segundos
_MASTER_KEY = b"DC_2026_MASTER_SIGN_KEY_v3"


def _cache_path(prog_id: str) -> Path:
    appdata = Path(os.environ.get("APPDATA", Path.home()))
    folder = appdata / f"DeepCore {prog_id}"
    folder.mkdir(parents=True, exist_ok=True)
    return folder / ".lic"


def _sign(data: str) -> str:
    return hmac.new(_MASTER_KEY, data.encode(), hashlib.sha256).hexdigest()


def _cache_write(prog_id: str, codigo: str, datos: dict) -> None:
    payload = json.dumps({"ts": time.time(), "codigo": codigo, "datos": datos})
    sig = _sign(payload)
    path = _cache_path(prog_id)
    # XOR simple para que no sea texto plano
    key_bytes = (_MASTER_KEY * ((len(payload) // len(_MASTER_KEY)) + 1))[:len(payload)]
    cifrado = bytes(a ^ b for a, b in zip(payload.encode(), key_bytes))
    path.write_bytes(cifrado + b"||" + sig.encode())


def _cache_read(prog_id: str) -> dict | None:
    path = _cache_path(prog_id)
    if not path.exists():
        return None
    try:
        raw = path.read_bytes()
        sep = raw.rfind(b"||")
        if sep == -1:
            return None
        cifrado, sig_stored = raw[:sep], raw[sep + 2:].decode()
        key_bytes = (_MASTER_KEY * ((len(cifrado) // len(_MASTER_KEY)) + 1))[:len(cifrado)]
        payload = bytes(a ^ b for a, b in zip(cifrado, key_bytes)).decode()
        if _sign(payload) != sig_stored:
            return None
        data = json.loads(payload)
        if time.time() - data["ts"] > CACHE_TTL:
            return None
        return data
    except Exception:
        return None


def verificar(prog_id: str, codigo: str) -> tuple[bool, str]:
    """
    Verifica una licencia. Retorna (ok, mensaje).
    Intenta servidor primero, cae a caché si no hay internet.
    """
    codigo = codigo.strip().upper()
    if not codigo:
        return False, "Ingresa un código de licencia."

    # Intentar servidor
    try:
        url = f"{SERVIDOR}/api/licencia/verificar"
        body = json.dumps({"codigo": codigo, "programa": prog_id}).encode()
        req = urllib.request.Request(
            url, data=body,
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        with urllib.request.urlopen(req, timeout=8) as resp:
            resultado = json.loads(resp.read())

        if resultado.get("activa"):
            _cache_write(prog_id, codigo, resultado)
            return True, resultado.get("mensaje", "Licencia activa.")
        else:
            return False, resultado.get("mensaje", "Licencia inválida o vencida.")

    except urllib.error.URLError:
        # Sin internet: intentar caché
        cache = _cache_read(prog_id)
        if cache and cache.get("codigo") == codigo:
            return True, "Licencia verificada (modo offline)."
        return False, "Sin conexión. Verifica tu internet o contacta soporte."

    except Exception as e:
        return False, f"Error al verificar: {e}"


def limpiar_cache(prog_id: str) -> None:
    path = _cache_path(prog_id)
    if path.exists():
        path.unlink()


def get_info_cached(prog_id: str) -> dict:
    cache = _cache_read(prog_id)
    if cache:
        return cache.get("datos", {})
    return {}
