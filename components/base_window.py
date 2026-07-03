"""
Ventana base universal DeepCore.
Oculta la consola, configura ícono, maneja licencia y estructura principal.
"""
import sys
import ctypes
import customtkinter as ctk
from ..theme import Colors, Sizes
from ..licencia import verificar, _cache_read
from .login_screen import LoginScreen
from .sidebar import Sidebar, SidebarItem


def _hide_console():
    if sys.platform == "win32":
        try:
            ctypes.windll.user32.ShowWindow(
                ctypes.windll.kernel32.GetConsoleWindow(), 0
            )
        except Exception:
            pass


class BaseWindow(ctk.CTk):
    """
    Ventana principal base para todos los programas DeepCore.
    Subclasear y llamar super().__init__(), luego definir:
      - PROG_ID: str
      - PROG_NAME: str
      - NAV_ITEMS: list[SidebarItem]
      - build_section(key): retorna el Frame de la sección
    """

    PROG_ID   = "BASE"
    PROG_NAME = "DeepCore"
    VERSION   = "2.0.0"
    NAV_ITEMS: list[SidebarItem] = []

    def __init__(self):
        _hide_console()
        super().__init__()

        self.title(f"{self.PROG_NAME} — DeepCore")
        self.configure(fg_color=Colors.BG)
        self.geometry("1280x740")
        self.minsize(1024, 600)
        self._set_icon()
        self._center_window()

        self._license_code: str = ""
        self._active_section: str = ""
        self._section_frames: dict[str, ctk.CTkFrame] = {}

        self._check_license()

    def _set_icon(self):
        try:
            import sys
            base = getattr(sys, "_MEIPASS", None)
            if base:
                icon_path = f"{base}/deepcore_icon.ico"
            else:
                from pathlib import Path
                icon_path = str(Path(__file__).parent.parent.parent /
                                f"{self.PROG_NAME}" / "deepcore_icon.ico")
            self.iconbitmap(icon_path)
        except Exception:
            pass

    def _center_window(self):
        self.update_idletasks()
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        w, h = 1280, 740
        self.geometry(f"{w}x{h}+{(sw-w)//2}+{(sh-h)//2}")

    def _check_license(self):
        cache = _cache_read(self.PROG_ID)
        if cache:
            self._license_code = cache.get("codigo", "")
            self._build_main_ui()
        else:
            self._show_login()

    def _show_login(self):
        LoginScreen(self, self.PROG_ID, self.PROG_NAME,
                    on_success=self._on_license_ok)

    def _on_license_ok(self, codigo: str):
        self._license_code = codigo
        # Limpiar login screen
        for widget in self.winfo_children():
            widget.destroy()
        self._build_main_ui()

    def _build_main_ui(self):
        # Layout: sidebar izquierdo + contenido derecho
        self._sidebar = Sidebar(
            self,
            prog_name=self.PROG_NAME,
            items=self.NAV_ITEMS,
            on_select=self._navigate,
            initial_key=self.NAV_ITEMS[0].key if self.NAV_ITEMS else None,
        )
        self._sidebar.pack(side="left", fill="y")

        self._content = ctk.CTkFrame(self, fg_color=Colors.BG2, corner_radius=0)
        self._content.pack(side="left", fill="both", expand=True)

        # Cargar sección inicial
        if self.NAV_ITEMS:
            self._navigate(self.NAV_ITEMS[0].key)

    def _navigate(self, key: str):
        if key == self._active_section:
            return

        # Ocultar sección actual
        if self._active_section in self._section_frames:
            self._section_frames[self._active_section].pack_forget()

        # Mostrar / crear nueva sección
        if key not in self._section_frames:
            frame = self.build_section(key)
            if frame:
                self._section_frames[key] = frame

        if key in self._section_frames:
            self._section_frames[key].pack(fill="both", expand=True)

        self._active_section = key

    def build_section(self, key: str) -> ctk.CTkFrame | None:
        """Subclases deben sobrescribir este método para retornar el Frame de cada sección."""
        raise NotImplementedError(f"build_section('{key}') no implementado")

    def refresh_section(self, key: str = None):
        """Recarga la sección activa o la indicada."""
        target = key or self._active_section
        if target in self._section_frames:
            self._section_frames[target].destroy()
            del self._section_frames[target]
        self._navigate(target)
