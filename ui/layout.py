import tkinter as tk
from config import *


def page(app, title):
    frame = tk.Frame(app, bg=BG)
    frame.pack(fill="both", expand=True)

    tk.Label(frame, text=title, fg=FG, bg=BG, font=FONT_TITLE).pack(pady=10)
    return frame
