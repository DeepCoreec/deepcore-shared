"""
Pantalla de activación de licencia universal DeepCore.
Se muestra al inicio si no hay licencia válida en caché.
"""
import customtkinter as ctk
from ..theme import Colors, Fonts, Sizes, Styles
from ..licencia import verificar


class LoginScreen(ctk.CTkFrame):
    """
    Pantalla de ingreso de código de licencia.
    Al validar exitosamente llama a on_success(codigo).
    """

    def __init__(self, master, prog_id: str, prog_name: str, on_success):
        super().__init__(master, fg_color=Colors.BG, corner_radius=0)
        self._prog_id = prog_id
        self._prog_name = prog_name
        self._on_success = on_success
        self._build_ui()

    def _build_ui(self):
        self.place(relx=0, rely=0, relwidth=1, relheight=1)

        # Contenedor centrado
        box = ctk.CTkFrame(self, fg_color=Colors.CARD, corner_radius=Sizes.RADIUS_LG,
                           width=440, height=380)
        box.place(relx=0.5, rely=0.5, anchor="center")
        box.pack_propagate(False)

        inner = ctk.CTkFrame(box, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=36, pady=36)

        # Logo texto
        ctk.CTkLabel(inner, text="DeepCore", font=("Segoe UI Semibold", 26, "bold"),
                     text_color=Colors.GREEN).pack(anchor="w")

        ctk.CTkLabel(inner, text=self._prog_name, font=Fonts.H2,
                     text_color=Colors.TEXT_MUTED).pack(anchor="w", pady=(2, 24))

        ctk.CTkLabel(inner, text="Código de licencia", font=Fonts.LABEL,
                     text_color=Colors.TEXT_MUTED, fg_color="transparent").pack(anchor="w")

        self._entry = ctk.CTkEntry(inner, placeholder_text="XXXX-XXXX-XXXX-XXXX",
                                   **Styles.ENTRY)
        self._entry.pack(fill="x", pady=(4, 4))
        self._entry.bind("<Return>", lambda _: self._validar())

        self._lbl_error = ctk.CTkLabel(inner, text="", font=Fonts.BODY_SM,
                                       text_color=Colors.RED, fg_color="transparent",
                                       height=18)
        self._lbl_error.pack(anchor="w", pady=(0, 12))

        self._btn = ctk.CTkButton(inner, text="Activar licencia",
                                  command=self._validar, **Styles.BTN_PRIMARY)
        self._btn.pack(fill="x")

        ctk.CTkLabel(inner, text="¿No tienes licencia? deepcore.ec",
                     font=Fonts.BODY_SM, text_color=Colors.TEXT_DIM,
                     fg_color="transparent").pack(pady=(20, 0))

    def _validar(self):
        codigo = self._entry.get().strip()
        self._btn.configure(state="disabled", text="Verificando...")
        self._lbl_error.configure(text="")
        self.update()

        ok, msg = verificar(self._prog_id, codigo)

        if ok:
            self._on_success(codigo)
        else:
            self._lbl_error.configure(text=msg)
            self._btn.configure(state="normal", text="Activar licencia")
