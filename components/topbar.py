"""
Barra superior universal DeepCore: título de sección + búsqueda + acciones.
"""
import customtkinter as ctk
from ..theme import Colors, Fonts, Sizes, Styles


class Topbar(ctk.CTkFrame):
    """
    Barra superior de contenido. Muestra el título de sección activa,
    campo de búsqueda opcional y botones de acción.
    """

    def __init__(self, master, title: str = "", on_search=None):
        super().__init__(master, fg_color=Colors.BG2, corner_radius=0,
                         height=Sizes.TOPBAR_H, border_color=Colors.BORDER,
                         border_width=0)
        self.pack_propagate(False)
        self._on_search = on_search
        self._action_buttons: list[ctk.CTkButton] = []

        self._build_ui(title)

    def _build_ui(self, title: str):
        inner = ctk.CTkFrame(self, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=Sizes.PAD, pady=0)

        # Título izquierdo
        self._lbl_title = ctk.CTkLabel(
            inner, text=title, font=Fonts.H2,
            text_color=Colors.TEXT, fg_color="transparent",
        )
        self._lbl_title.pack(side="left")

        # Área derecha
        right = ctk.CTkFrame(inner, fg_color="transparent")
        right.pack(side="right")

        # Búsqueda
        if self._on_search is not None:
            self._search = ctk.CTkEntry(
                right, placeholder_text="Buscar...",
                width=200, height=32,
                **{k: v for k, v in Styles.ENTRY.items() if k != "height"},
            )
            self._search.pack(side="left", padx=(0, 8))
            self._search.bind("<KeyRelease>", lambda _: self._on_search(
                self._search.get()))
        else:
            self._search = None

        self._btn_container = right

    def set_title(self, title: str):
        self._lbl_title.configure(text=title)

    def add_button(self, text: str, command, style: str = "primary") -> ctk.CTkButton:
        """Agrega un botón de acción a la derecha del topbar."""
        kwargs = Styles.BTN_PRIMARY if style == "primary" else Styles.BTN_SECONDARY
        btn = ctk.CTkButton(self._btn_container, text=text, command=command,
                            **kwargs, width=120, height=32)
        btn.pack(side="left", padx=(0, 4))
        self._action_buttons.append(btn)
        return btn

    def get_search_text(self) -> str:
        return self._search.get() if self._search else ""

    def clear_search(self):
        if self._search:
            self._search.delete(0, "end")
