"""
Clase base para bases de datos SQLite con cifrado XOR+base64.
Todos los programas DeepCore heredan de esta clase.
"""
import sqlite3
import base64
import os
from pathlib import Path
from typing import Any


class DeepCoreDB:
    """
    Base de datos SQLite con valores cifrados en columnas TEXT.
    El cifrado es ligero (XOR+base64) para proteger de lectura casual.
    Para cifrado fuerte se recomienda SQLCipher en proyectos enterprise.
    """

    _CIPHER_PREFIX = "dc1:"

    def __init__(self, prog_id: str, db_name: str = "data.db"):
        appdata = Path(os.environ.get("APPDATA", Path.home()))
        self._folder = appdata / f"DeepCore {prog_id}"
        self._folder.mkdir(parents=True, exist_ok=True)
        self._db_path = self._folder / db_name
        self._key = self._derive_key(prog_id)
        self._conn: sqlite3.Connection | None = None

    def _derive_key(self, prog_id: str) -> bytes:
        seed = f"DC_{prog_id}_2026_DB_KEY".encode()
        # Repetir hasta 32 bytes
        return (seed * 4)[:32]

    def connect(self) -> sqlite3.Connection:
        if self._conn is None:
            self._conn = sqlite3.connect(
                str(self._db_path),
                check_same_thread=False,
                timeout=10,
            )
            self._conn.row_factory = sqlite3.Row
            self._conn.execute("PRAGMA journal_mode=WAL")
            self._conn.execute("PRAGMA foreign_keys=ON")
        return self._conn

    def close(self):
        if self._conn:
            self._conn.close()
            self._conn = None

    def execute(self, sql: str, params: tuple = ()) -> sqlite3.Cursor:
        return self.connect().execute(sql, params)

    def executemany(self, sql: str, params_list: list) -> sqlite3.Cursor:
        return self.connect().executemany(sql, params_list)

    def commit(self):
        self.connect().commit()

    def fetchall(self, sql: str, params: tuple = ()) -> list[sqlite3.Row]:
        return self.execute(sql, params).fetchall()

    def fetchone(self, sql: str, params: tuple = ()) -> sqlite3.Row | None:
        return self.execute(sql, params).fetchone()

    def lastrowid(self, sql: str, params: tuple = ()) -> int:
        cur = self.execute(sql, params)
        self.commit()
        return cur.lastrowid

    # ── Cifrado / descifrado de valores ──────────────────────────────────────

    def enc(self, value: Any) -> str:
        if value is None:
            return ""
        text = str(value).encode("utf-8")
        key_rep = (self._key * ((len(text) // len(self._key)) + 1))[:len(text)]
        xored = bytes(a ^ b for a, b in zip(text, key_rep))
        return self._CIPHER_PREFIX + base64.b64encode(xored).decode()

    def dec(self, value: str | None) -> str:
        if not value or not str(value).startswith(self._CIPHER_PREFIX):
            return value or ""
        try:
            raw = base64.b64decode(str(value)[len(self._CIPHER_PREFIX):])
            key_rep = (self._key * ((len(raw) // len(self._key)) + 1))[:len(raw)]
            return bytes(a ^ b for a, b in zip(raw, key_rep)).decode("utf-8")
        except Exception:
            return str(value)

    # ── Config clave-valor ────────────────────────────────────────────────────

    def init_config_table(self):
        self.execute("""
            CREATE TABLE IF NOT EXISTS config (
                clave TEXT PRIMARY KEY,
                valor TEXT NOT NULL
            )
        """)
        self.commit()

    def get_config(self, clave: str, default: str = "") -> str:
        row = self.fetchone("SELECT valor FROM config WHERE clave=?", (clave,))
        return self.dec(row["valor"]) if row else default

    def set_config(self, clave: str, valor: str):
        self.execute(
            "INSERT OR REPLACE INTO config(clave, valor) VALUES(?,?)",
            (clave, self.enc(valor))
        )
        self.commit()

    # ── Path de la carpeta de datos ──────────────────────────────────────────

    @property
    def data_folder(self) -> Path:
        return self._folder
