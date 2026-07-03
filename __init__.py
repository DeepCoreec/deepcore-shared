"""
deepcore_shared — Librería compartida para todos los programas DeepCore v2.0
"""
from .theme import Colors, Fonts, Sizes, Styles
from .licencia import verificar, limpiar_cache, get_info_cached
from .db_base import DeepCoreDB
from .components import (BaseWindow, LoginScreen, Sidebar, SidebarItem,
                          Topbar, DataTable, FormModal, StatsCard, StatsRow)
from .utils import (validar_cedula, validar_ruc, validar_email,
                    fmt_moneda, fmt_fecha, fmt_fecha_iso, fmt_secuencial,
                    exportar_pdf, exportar_excel)

__version__ = "2.0.0"
__author__  = "DeepCore Ecuador"
