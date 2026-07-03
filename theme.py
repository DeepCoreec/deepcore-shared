"""
DeepCore Design System — tokens de diseño compartidos por todos los programas.
Paleta OLED dark, acento verde esmeralda, tipografía Segoe UI.
"""
import customtkinter as ctk

# ─── Modo global ──────────────────────────────────────────────────────────────
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

# ─── Paleta de colores ────────────────────────────────────────────────────────
class Colors:
    # Fondos
    BG           = "#080d18"
    BG2          = "#0a0f1e"
    SURFACE      = "#0f172a"
    CARD         = "#111827"
    CARD_HOVER   = "#1a2235"

    # Acento principal
    GREEN        = "#10B981"
    GREEN_LIGHT  = "#34D399"
    GREEN_DARK   = "#059669"
    GREEN_DIM    = "#064e3b"

    # Acentos secundarios
    BLUE         = "#3B82F6"
    AMBER        = "#F59E0B"
    RED          = "#EF4444"
    MAUVE        = "#C084FC"
    CYAN         = "#06B6D4"

    # Texto
    TEXT         = "#f8fafc"
    TEXT_MUTED   = "#94a3b8"
    TEXT_DIM     = "#475569"

    # Bordes
    BORDER       = "#1e293b"
    BORDER_FOCUS = "#10B981"

    # Sidebar
    SIDEBAR_BG   = "#080d18"
    SIDEBAR_SEL  = "#0f2318"

    # Estados
    SUCCESS      = "#10B981"
    WARNING      = "#F59E0B"
    ERROR        = "#EF4444"
    INFO         = "#3B82F6"


# ─── Tipografía ───────────────────────────────────────────────────────────────
class Fonts:
    FAMILY_BODY    = "Segoe UI"
    FAMILY_HEADING = "Segoe UI Semibold"
    FAMILY_MONO    = "Consolas"

    TITLE   = (FAMILY_HEADING, 22, "bold")
    H1      = (FAMILY_HEADING, 18, "bold")
    H2      = (FAMILY_HEADING, 15, "bold")
    H3      = (FAMILY_HEADING, 13, "bold")
    BODY    = (FAMILY_BODY, 13)
    BODY_SM = (FAMILY_BODY, 12)
    LABEL   = (FAMILY_BODY, 11)
    MONO    = (FAMILY_MONO, 12)
    KPI     = (FAMILY_HEADING, 28, "bold")


# ─── Dimensiones ──────────────────────────────────────────────────────────────
class Sizes:
    RADIUS_SM   = 6
    RADIUS      = 10
    RADIUS_LG   = 14

    SIDEBAR_W   = 220
    TOPBAR_H    = 52
    STATUSBAR_H = 28

    PAD_SM      = 8
    PAD         = 16
    PAD_LG      = 24


# ─── Estilos de widgets ──────────────────────────────────────────────────────
class Styles:
    """Kwargs predefinidos para widgets CTk comunes."""

    CARD = dict(
        fg_color=Colors.CARD,
        corner_radius=Sizes.RADIUS,
    )

    BTN_PRIMARY = dict(
        fg_color=Colors.GREEN,
        hover_color=Colors.GREEN_DARK,
        text_color="#000000",
        corner_radius=Sizes.RADIUS_SM,
        font=Fonts.H3,
        height=36,
    )

    BTN_SECONDARY = dict(
        fg_color=Colors.SURFACE,
        hover_color=Colors.CARD_HOVER,
        text_color=Colors.TEXT,
        border_color=Colors.BORDER,
        border_width=1,
        corner_radius=Sizes.RADIUS_SM,
        font=Fonts.BODY,
        height=36,
    )

    BTN_DANGER = dict(
        fg_color="#3d0f0f",
        hover_color="#7f1d1d",
        text_color=Colors.RED,
        border_color="#7f1d1d",
        border_width=1,
        corner_radius=Sizes.RADIUS_SM,
        font=Fonts.BODY,
        height=36,
    )

    ENTRY = dict(
        fg_color=Colors.SURFACE,
        border_color=Colors.BORDER,
        text_color=Colors.TEXT,
        placeholder_text_color=Colors.TEXT_DIM,
        corner_radius=Sizes.RADIUS_SM,
        height=38,
        font=Fonts.BODY,
    )

    COMBO = dict(
        fg_color=Colors.SURFACE,
        border_color=Colors.BORDER,
        text_color=Colors.TEXT,
        button_color=Colors.SURFACE,
        button_hover_color=Colors.CARD_HOVER,
        dropdown_fg_color=Colors.CARD,
        dropdown_hover_color=Colors.CARD_HOVER,
        dropdown_text_color=Colors.TEXT,
        corner_radius=Sizes.RADIUS_SM,
        height=38,
        font=Fonts.BODY,
    )

    LABEL_MUTED = dict(
        text_color=Colors.TEXT_MUTED,
        font=Fonts.BODY_SM,
        fg_color="transparent",
    )

    LABEL_HEADING = dict(
        text_color=Colors.TEXT,
        font=Fonts.H1,
        fg_color="transparent",
    )

    SCROLLABLE_FRAME = dict(
        fg_color=Colors.BG2,
        scrollbar_button_color=Colors.BORDER,
        scrollbar_button_hover_color=Colors.GREEN_DARK,
        corner_radius=0,
    )
