"""
Tabla de datos reutilizable DeepCore con búsqueda, ordenamiento y acciones por fila.
"""
import customtkinter as ctk
from ..theme import Colors, Fonts, Sizes


class DataTable(ctk.CTkFrame):
    """
    Tabla de datos con columnas configurables, scroll vertical,
    selección de fila y callback on_row_click(row_data).
    """

    def __init__(self, master, columns: list[dict], on_row_click=None,
                 on_row_double_click=None, row_height: int = 40):
        """
        columns: [{"key": "ruc", "label": "RUC", "width": 130, "align": "w"}, ...]
        """
        super().__init__(master, fg_color=Colors.BG2, corner_radius=0)
        self._columns = columns
        self._on_click = on_row_click
        self._on_dbl = on_row_double_click
        self._row_height = row_height
        self._rows: list[dict] = []
        self._all_rows: list[dict] = []
        self._row_widgets: list[ctk.CTkFrame] = []
        self._selected_idx: int | None = None

        self._build_ui()

    def _build_ui(self):
        # Cabecera
        header = ctk.CTkFrame(self, fg_color=Colors.SURFACE, corner_radius=0, height=36)
        header.pack(fill="x")
        header.pack_propagate(False)

        for col in self._columns:
            lbl = ctk.CTkLabel(
                header, text=col["label"].upper(),
                font=("Segoe UI", 10, "bold"),
                text_color=Colors.TEXT_DIM, fg_color="transparent",
                anchor=col.get("align", "w"),
                width=col.get("width", 120),
            )
            lbl.pack(side="left", padx=(Sizes.PAD, 0), pady=0)

        # Separador
        ctk.CTkFrame(self, fg_color=Colors.BORDER, height=1).pack(fill="x")

        # Scroll area
        self._scroll = ctk.CTkScrollableFrame(
            self,
            fg_color=Colors.BG2,
            scrollbar_button_color=Colors.BORDER,
            scrollbar_button_hover_color=Colors.GREEN_DARK,
            corner_radius=0,
        )
        self._scroll.pack(fill="both", expand=True)

        # Mensaje vacío
        self._empty_lbl = ctk.CTkLabel(
            self._scroll, text="Sin registros",
            font=Fonts.BODY, text_color=Colors.TEXT_DIM, fg_color="transparent",
        )

    def load(self, rows: list[dict]):
        """Carga o recarga filas. rows es lista de dicts."""
        self._rows = list(rows)
        self._all_rows = list(rows)
        self._selected_idx = None
        self._render()

    def _render(self):
        for w in self._row_widgets:
            w.destroy()
        self._row_widgets.clear()

        if not self._rows:
            self._empty_lbl.pack(pady=40)
            return

        self._empty_lbl.pack_forget()

        for idx, row in enumerate(self._rows):
            self._add_row(idx, row)

    def _add_row(self, idx: int, row: dict):
        bg = Colors.BG2 if idx % 2 == 0 else Colors.CARD
        frame = ctk.CTkFrame(
            self._scroll, fg_color=bg, corner_radius=0,
            height=self._row_height,
        )
        frame.pack(fill="x")
        frame.pack_propagate(False)

        for col in self._columns:
            val = str(row.get(col["key"], ""))
            # Truncar si es muy largo
            if len(val) > 40:
                val = val[:38] + "…"
            lbl = ctk.CTkLabel(
                frame, text=val, font=Fonts.BODY,
                text_color=Colors.TEXT, fg_color="transparent",
                anchor=col.get("align", "w"),
                width=col.get("width", 120),
            )
            lbl.pack(side="left", padx=(Sizes.PAD, 0))

        # Eventos
        for widget in [frame] + frame.winfo_children():
            widget.bind("<Button-1>", lambda e, i=idx: self._on_row_click(i))
            widget.bind("<Double-Button-1>", lambda e, i=idx: self._on_row_dbl(i))
            widget.bind("<Enter>", lambda e, f=frame: f.configure(fg_color=Colors.CARD_HOVER))
            widget.bind("<Leave>", lambda e, f=frame, i=idx: f.configure(
                fg_color=Colors.SIDEBAR_SEL if i == self._selected_idx else
                (Colors.BG2 if i % 2 == 0 else Colors.CARD)
            ))

        self._row_widgets.append(frame)

    def _on_row_click(self, idx: int):
        # Limpiar selección anterior
        if self._selected_idx is not None and self._selected_idx < len(self._row_widgets):
            prev = self._selected_idx
            bg = Colors.BG2 if prev % 2 == 0 else Colors.CARD
            self._row_widgets[prev].configure(fg_color=bg)

        self._selected_idx = idx
        self._row_widgets[idx].configure(fg_color=Colors.SIDEBAR_SEL)

        if self._on_click:
            self._on_click(self._rows[idx])

    def _on_row_dbl(self, idx: int):
        if self._on_dbl:
            self._on_dbl(self._rows[idx])

    def get_selected(self) -> dict | None:
        if self._selected_idx is not None and self._selected_idx < len(self._rows):
            return self._rows[self._selected_idx]
        return None

    def filter(self, text: str):
        """Filtra las filas por texto en cualquier columna."""
        if not text:
            self._rows = list(self._all_rows)
        else:
            t = text.lower()
            self._rows = [r for r in self._all_rows
                          if any(t in str(v).lower() for v in r.values())]
        self._selected_idx = None
        self._render()
