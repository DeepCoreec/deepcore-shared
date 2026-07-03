"""
Modal de formulario universal DeepCore.
Soporte para campos: text, combo, date, textarea, number.
"""
import customtkinter as ctk
from ..theme import Colors, Fonts, Sizes, Styles


class FormModal(ctk.CTkToplevel):
    """
    Modal con campos configurables. Llama a on_save(data) al guardar.

    fields: [
        {"key": "nombre", "label": "Nombre", "type": "text", "required": True},
        {"key": "tipo",   "label": "Tipo",   "type": "combo", "options": ["A","B"]},
        {"key": "notas",  "label": "Notas",  "type": "textarea"},
    ]
    """

    def __init__(self, master, title: str, fields: list[dict],
                 on_save, initial_data: dict = None, width: int = 480):
        super().__init__(master)
        self.title(title)
        self.configure(fg_color=Colors.BG)
        self.resizable(False, False)
        self.grab_set()

        self._fields = fields
        self._on_save = on_save
        self._initial = initial_data or {}
        self._widgets: dict[str, ctk.CTkBaseClass] = {}

        self._build_ui(title, width)
        self._center()

    def _build_ui(self, title: str, width: int):
        self.geometry(f"{width}x{self._calc_height()}")

        # Header
        header = ctk.CTkFrame(self, fg_color=Colors.CARD, corner_radius=0, height=52)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(header, text=title, font=Fonts.H2, text_color=Colors.TEXT,
                     fg_color="transparent").pack(side="left", padx=Sizes.PAD)

        # Scroll de campos
        scroll = ctk.CTkScrollableFrame(self, fg_color=Colors.BG, corner_radius=0,
                                        scrollbar_button_color=Colors.BORDER)
        scroll.pack(fill="both", expand=True, padx=Sizes.PAD, pady=Sizes.PAD)

        for field in self._fields:
            self._add_field(scroll, field)

        # Footer con botones
        footer = ctk.CTkFrame(self, fg_color=Colors.CARD, corner_radius=0, height=56)
        footer.pack(fill="x", side="bottom")
        footer.pack_propagate(False)

        ctk.CTkButton(footer, text="Cancelar", command=self.destroy,
                      **Styles.BTN_SECONDARY, width=110).pack(side="right", padx=8, pady=10)
        ctk.CTkButton(footer, text="Guardar", command=self._guardar,
                      **Styles.BTN_PRIMARY, width=110).pack(side="right", pady=10)

        self._lbl_error = ctk.CTkLabel(footer, text="", font=Fonts.BODY_SM,
                                       text_color=Colors.RED, fg_color="transparent")
        self._lbl_error.pack(side="left", padx=Sizes.PAD)

    def _add_field(self, parent, field: dict):
        container = ctk.CTkFrame(parent, fg_color="transparent")
        container.pack(fill="x", pady=6)

        label_text = field["label"]
        if field.get("required"):
            label_text += " *"

        ctk.CTkLabel(container, text=label_text, font=Fonts.LABEL,
                     text_color=Colors.TEXT_MUTED, fg_color="transparent",
                     anchor="w").pack(fill="x")

        initial_val = self._initial.get(field["key"], "")
        ftype = field.get("type", "text")

        if ftype == "textarea":
            widget = ctk.CTkTextbox(container, height=80, fg_color=Colors.SURFACE,
                                    border_color=Colors.BORDER, border_width=1,
                                    text_color=Colors.TEXT, font=Fonts.BODY,
                                    corner_radius=Sizes.RADIUS_SM)
            widget.pack(fill="x")
            if initial_val:
                widget.insert("1.0", initial_val)

        elif ftype == "combo":
            widget = ctk.CTkComboBox(container, values=field.get("options", []),
                                     **Styles.COMBO)
            widget.pack(fill="x")
            if initial_val:
                widget.set(initial_val)
            elif field.get("options"):
                widget.set(field["options"][0])

        elif ftype == "number":
            widget = ctk.CTkEntry(container, **Styles.ENTRY)
            widget.pack(fill="x")
            if initial_val:
                widget.insert(0, str(initial_val))

        else:  # text / date / email
            widget = ctk.CTkEntry(container,
                                  placeholder_text=field.get("placeholder", ""),
                                  **Styles.ENTRY)
            widget.pack(fill="x")
            if initial_val:
                widget.insert(0, str(initial_val))

        self._widgets[field["key"]] = widget

    def _calc_height(self) -> int:
        base = 52 + 56 + 32  # header + footer + padding
        for f in self._fields:
            base += 80 if f.get("type") == "textarea" else 60
        return min(max(base, 300), 700)

    def _center(self):
        self.update_idletasks()
        x = (self.winfo_screenwidth() - self.winfo_width()) // 2
        y = (self.winfo_screenheight() - self.winfo_height()) // 2
        self.geometry(f"+{x}+{y}")

    def _get_value(self, key: str) -> str:
        w = self._widgets[key]
        if isinstance(w, ctk.CTkTextbox):
            return w.get("1.0", "end").strip()
        elif isinstance(w, ctk.CTkComboBox):
            return w.get()
        else:
            return w.get().strip()

    def _guardar(self):
        data = {}
        for field in self._fields:
            val = self._get_value(field["key"])
            if field.get("required") and not val:
                self._lbl_error.configure(
                    text=f"'{field['label']}' es obligatorio.")
                return
            data[field["key"]] = val

        self._on_save(data)
        self.destroy()

    def set_error(self, msg: str):
        self._lbl_error.configure(text=msg)
