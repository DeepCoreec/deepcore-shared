"""
Tarjetas KPI (Key Performance Indicator) para dashboards DeepCore.
"""
import customtkinter as ctk
from ..theme import Colors, Fonts, Sizes


class StatsCard(ctk.CTkFrame):
    """
    Tarjeta de estadística con valor grande, etiqueta y color de acento.
    """

    def __init__(self, master, label: str, value: str = "—",
                 accent: str = Colors.GREEN, icon: str = "●", **kwargs):
        super().__init__(master, fg_color=Colors.CARD, corner_radius=Sizes.RADIUS,
                         **kwargs)
        self._accent = accent
        self._build_ui(label, value, icon, accent)

    def _build_ui(self, label: str, value: str, icon: str, accent: str):
        # Barra de color superior
        bar = ctk.CTkFrame(self, fg_color=accent, height=3, corner_radius=0)
        bar.pack(fill="x")

        inner = ctk.CTkFrame(self, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=Sizes.PAD, pady=Sizes.PAD)

        # Icono + etiqueta
        top = ctk.CTkFrame(inner, fg_color="transparent")
        top.pack(fill="x")
        ctk.CTkLabel(top, text=icon, font=("Segoe UI", 16),
                     text_color=accent, fg_color="transparent").pack(side="left")
        ctk.CTkLabel(top, text=label.upper(), font=("Segoe UI", 10, "bold"),
                     text_color=Colors.TEXT_DIM, fg_color="transparent").pack(
            side="left", padx=(6, 0))

        # Valor grande
        self._lbl_value = ctk.CTkLabel(
            inner, text=value, font=Fonts.KPI,
            text_color=Colors.TEXT, fg_color="transparent", anchor="w",
        )
        self._lbl_value.pack(fill="x", pady=(4, 0))

    def update_value(self, value: str):
        self._lbl_value.configure(text=value)


class StatsRow(ctk.CTkFrame):
    """
    Fila horizontal de N tarjetas StatsCard, distribuidas uniformemente.
    """

    def __init__(self, master, cards_data: list[dict], **kwargs):
        """
        cards_data: [{"label": "Facturas", "value": "120", "accent": "#10B981", "icon": "📄"}]
        """
        super().__init__(master, fg_color="transparent", **kwargs)
        self._cards: dict[str, StatsCard] = {}

        for i, data in enumerate(cards_data):
            card = StatsCard(
                self,
                label=data.get("label", ""),
                value=data.get("value", "—"),
                accent=data.get("accent", Colors.GREEN),
                icon=data.get("icon", "●"),
            )
            card.grid(row=0, column=i, sticky="nsew", padx=(0, Sizes.PAD_SM))
            self.grid_columnconfigure(i, weight=1)
            if "key" in data:
                self._cards[data["key"]] = card

    def update(self, key: str, value: str):
        if key in self._cards:
            self._cards[key].update_value(value)
