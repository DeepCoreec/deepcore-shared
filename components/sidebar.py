"""
Sidebar de navegación lateral universal DeepCore.
"""
import customtkinter as ctk
from ..theme import Colors, Fonts, Sizes


class SidebarItem:
    def __init__(self, key: str, label: str, icon: str):
        self.key = key
        self.label = label
        self.icon = icon


class Sidebar(ctk.CTkFrame):
    """
    Sidebar izquierdo con logo, secciones de navegación e ítem de configuración.
    Llama a on_select(key) al hacer clic en un ítem.
    """

    def __init__(self, master, prog_name: str, items: list[SidebarItem],
                 on_select, initial_key: str = None):
        super().__init__(master, fg_color=Colors.SIDEBAR_BG, corner_radius=0,
                         width=Sizes.SIDEBAR_W)
        self.pack_propagate(False)
        self._items = items
        self._on_select = on_select
        self._buttons: dict[str, ctk.CTkButton] = {}
        self._selected = initial_key or (items[0].key if items else None)
        self._build_ui(prog_name)

    def _build_ui(self, prog_name: str):
        # Logo
        logo_frame = ctk.CTkFrame(self, fg_color="transparent", height=Sizes.TOPBAR_H)
        logo_frame.pack(fill="x", padx=Sizes.PAD, pady=(Sizes.PAD, 4))
        logo_frame.pack_propagate(False)

        ctk.CTkLabel(logo_frame, text="●", font=("Segoe UI", 14),
                     text_color=Colors.GREEN, fg_color="transparent").pack(
            side="left", padx=(0, 6))
        ctk.CTkLabel(logo_frame, text=prog_name, font=("Segoe UI Semibold", 13, "bold"),
                     text_color=Colors.TEXT, fg_color="transparent").pack(side="left")

        # Separador
        ctk.CTkFrame(self, fg_color=Colors.BORDER, height=1).pack(fill="x", padx=Sizes.PAD)

        # Ítems de navegación
        nav = ctk.CTkFrame(self, fg_color="transparent")
        nav.pack(fill="both", expand=True, padx=8, pady=8)

        for item in self._items:
            btn = ctk.CTkButton(
                nav,
                text=f"  {item.icon}  {item.label}",
                anchor="w",
                fg_color=Colors.SIDEBAR_SEL if item.key == self._selected else "transparent",
                hover_color=Colors.SIDEBAR_SEL,
                text_color=Colors.GREEN if item.key == self._selected else Colors.TEXT_MUTED,
                font=Fonts.BODY,
                height=38,
                corner_radius=Sizes.RADIUS_SM,
                command=lambda k=item.key: self._select(k),
            )
            btn.pack(fill="x", pady=1)
            self._buttons[item.key] = btn

        # Separador inferior
        ctk.CTkFrame(self, fg_color=Colors.BORDER, height=1).pack(fill="x", padx=Sizes.PAD)

        # Versión
        ctk.CTkLabel(self, text="DeepCore Suite • v2.0",
                     font=Fonts.LABEL, text_color=Colors.TEXT_DIM,
                     fg_color="transparent").pack(pady=10)

    def _select(self, key: str):
        if key == self._selected:
            return
        # Deseleccionar anterior
        if self._selected and self._selected in self._buttons:
            self._buttons[self._selected].configure(
                fg_color="transparent", text_color=Colors.TEXT_MUTED)
        # Seleccionar nuevo
        self._selected = key
        self._buttons[key].configure(
            fg_color=Colors.SIDEBAR_SEL, text_color=Colors.GREEN)
        self._on_select(key)

    def select(self, key: str):
        """Selección programática sin llamar on_select."""
        self._select(key)
