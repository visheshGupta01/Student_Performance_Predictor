import tkinter as tk
from config import *


def label(p, t):
    return tk.Label(p, text=t, fg=FG, bg=PANEL, font=FONT)


def entry(p):
    return tk.Entry(p, bg="#0c1311", fg=FG)


def button(p, t, cmd):
    return tk.Button(p, text=t, command=cmd, bg=EMERALD, fg="black")
