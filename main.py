import tkinter as tk
from tkinter import ttk

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Colors
BG_DARK = "#1a1a2e"
BG_PANEL = "#16213e"
BG_ACCENT = "#0f3460"
TEXT_PRIMARY = "#e2e2e2"
TEXT_SECONDARY = "#a0a0b0"
ACCENT_COLOR = "#00d4ff"
ACCENT_SECONDARY = "#e94560"

# Constants
k = 8.617e-5  # eV/K
Ef = 5  # eV
E = np.linspace(0, 10, 500)


def fermi_dirac(E, T):
    T = max(T, 1e-6)
    return 1 / (np.exp((E - Ef) / (k * T)) + 1)


def update_graph():
    try:
        T = float(temp_slider.get())
    except ValueError:
        return

    f = fermi_dirac(E, T)

    temp_value_label.config(text=f"{int(T)} K")

    ax.clear()
    ax.plot(E, f, color=ACCENT_COLOR, linewidth=2.5, label="Fermi-Dirac")
    ax.axvline(Ef, color=ACCENT_SECONDARY, linestyle="--", linewidth=1.5, alpha=0.8, label=f"Ef = {Ef} eV")
    ax.fill_between(E, f, alpha=0.1, color=ACCENT_COLOR)

    ax.set_title(f"Fermi-Dirac Distribution", fontsize=14, fontweight="bold", color=TEXT_PRIMARY, pad=15)
    ax.set_xlabel("Energy (eV)", fontsize=11, color=TEXT_SECONDARY)
    ax.set_ylabel("f(E)", fontsize=11, color=TEXT_SECONDARY)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 1.1)

    ax.tick_params(colors=TEXT_SECONDARY, labelsize=9)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(TEXT_SECONDARY)
    ax.spines["bottom"].set_color(TEXT_SECONDARY)
    ax.set_facecolor(BG_PANEL)
    ax.grid(True, alpha=0.15, color=TEXT_SECONDARY)
    ax.legend(loc="upper right", fontsize=9, facecolor=BG_ACCENT, edgecolor="none", labelcolor=TEXT_PRIMARY)

    canvas.draw()


root = tk.Tk()
root.title("Fermi-Dirac Distribution")
root.geometry("960x600")
root.configure(bg=BG_DARK)

# Main layout
main_frame = tk.Frame(root, bg=BG_DARK)
main_frame.pack(fill="both", expand=True, padx=16, pady=16)

# Graph panel (must be created before controls so ax/canvas exist for callbacks)
graph_frame = tk.Frame(main_frame, bg=BG_PANEL)
graph_frame.pack(side="right", fill="both", expand=True)

plt.style.use("dark_background")
fig, ax = plt.subplots(figsize=(6, 4), dpi=100)
fig.patch.set_facecolor(BG_PANEL)
fig.tight_layout(pad=2)

canvas = FigureCanvasTkAgg(fig, master=graph_frame)
canvas.draw()
canvas.get_tk_widget().pack(fill="both", expand=True)

# Control panel
control_frame = tk.Frame(main_frame, bg=BG_PANEL, relief="flat")
control_frame.pack(side="left", fill="y", padx=(0, 16))
control_frame.configure(width=220)

# Title in control panel
title_label = tk.Label(
    control_frame,
    text="Fermi-Dirac\nSimulation",
    bg=BG_PANEL,
    fg=ACCENT_COLOR,
    font=("Segoe UI", 16, "bold"),
    justify="center",
)
title_label.pack(pady=(24, 20))

# Separator
sep = tk.Frame(control_frame, height=2, bg=BG_ACCENT)
sep.pack(fill="x", padx=20, pady=(0, 24))

# Temperature section
temp_label = tk.Label(
    control_frame,
    text="TEMPERATURE",
    bg=BG_PANEL,
    fg=TEXT_SECONDARY,
    font=("Segoe UI", 9, "bold"),
)
temp_label.pack(anchor="w", padx=24)

temp_value_label = tk.Label(
    control_frame,
    text="300 K",
    bg=BG_PANEL,
    fg=ACCENT_COLOR,
    font=("Segoe UI", 28, "bold"),
)
temp_value_label.pack(anchor="w", padx=24, pady=(4, 16))

# Slider styling
slider_container = tk.Frame(control_frame, bg=BG_PANEL)
slider_container.pack(fill="x", padx=24, pady=(0, 24))

style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Custom.Horizontal.TScale",
    troughcolor=BG_ACCENT,
    background=BG_ACCENT,
    darkcolor=ACCENT_COLOR,
    lightcolor=ACCENT_COLOR,
    bordercolor=BG_ACCENT,
    sliderrelief="flat",
    sliderlength=20,
)
style.map(
    "Custom.Horizontal.TScale",
    background=[("active", ACCENT_COLOR)],
)

temp_slider = ttk.Scale(
    slider_container,
    from_=1,
    to=3000,
    orient="horizontal",
    style="Custom.Horizontal.TScale",
    command=lambda x: update_graph(),
)
temp_slider.set(300)
temp_slider.pack(fill="x")

# Min/Max labels
range_frame = tk.Frame(control_frame, bg=BG_PANEL)
range_frame.pack(fill="x", padx=24)

tk.Label(range_frame, text="1 K", bg=BG_PANEL, fg=TEXT_SECONDARY, font=("Segoe UI", 8)).pack(side="left")
tk.Label(range_frame, text="3000 K", bg=BG_PANEL, fg=TEXT_SECONDARY, font=("Segoe UI", 8)).pack(side="right")

# Info section
info_frame = tk.Frame(control_frame, bg=BG_ACCENT)
info_frame.pack(fill="x", padx=24, pady=(32, 24))

tk.Label(
    info_frame,
    text="PARAMETERS",
    bg=BG_ACCENT,
    fg=TEXT_SECONDARY,
    font=("Segoe UI", 8, "bold"),
).pack(anchor="w", padx=14, pady=(10, 6))

params = [
    ("Fermi Energy (Ef)", f"{Ef} eV"),
    ("Boltzmann (k)", f"{k:.3e} eV/K"),
    ("Energy Range", "0 - 10 eV"),
]

for label_text, value_text in params:
    row = tk.Frame(info_frame, bg=BG_ACCENT)
    row.pack(fill="x", padx=14, pady=4)
    tk.Label(row, text=label_text, bg=BG_ACCENT, fg=TEXT_SECONDARY, font=("Segoe UI", 8)).pack(side="left")
    tk.Label(row, text=value_text, bg=BG_ACCENT, fg=TEXT_PRIMARY, font=("Segoe UI", 8, "bold")).pack(side="right")

tk.Frame(info_frame, height=10, bg=BG_ACCENT).pack()

update_graph()

root.mainloop()
