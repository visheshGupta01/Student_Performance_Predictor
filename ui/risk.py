from ui.layout import page
import tkinter as tk
from tkinter import ttk
from ui.components import button


def show_risk(app):
    f = page(app, "Risk Detection System")

    # 🔥 Scrollable Setup
    main_frame = tk.Frame(f)
    main_frame.pack(fill="both", expand=True)

    canvas = tk.Canvas(main_frame, bg="#0f172a", highlightthickness=0)
    scrollbar = tk.Scrollbar(
        main_frame, orient="vertical", command=canvas.yview)

    scrollable_frame = tk.Frame(canvas, bg="#0f172a")

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")

    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # 🔥 Mouse wheel scrolling
    def _on_mousewheel(event):
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    canvas.bind_all("<MouseWheel>", _on_mousewheel)

    container = scrollable_frame

    # 🔙 Back Button
    button(container, "⬅ Back", lambda: app.goto("dashboard")).pack(pady=10)

    results = app.state.get("results", {})

    if not results:
        tk.Label(container, text="⚠️ Run prediction first",
                 fg="white", bg="#0f172a",
                 font=("Segoe UI", 12)).pack(pady=20)
        return

    # 🔥 Overall Risk
    avg_fail = sum(r["fail_probability_%"]
                   for r in results.values()) / len(results)

    if avg_fail > 60:
        color = "#ef4444"
    elif avg_fail > 40:
        color = "#f59e0b"
    else:
        color = "#22c55e"

    overall_card = tk.Frame(container, bg="#1e293b", padx=20, pady=15)
    overall_card.pack(fill="x", padx=20, pady=10)

    tk.Label(
        overall_card,
        text="Overall Risk",
        fg="white",
        bg="#1e293b",
        font=("Segoe UI", 12)
    ).pack(anchor="center")

    tk.Label(
        overall_card,
        text=f"{round(avg_fail)}%",
        fg=color,
        bg="#1e293b",
        font=("Segoe UI", 24, "bold")
    ).pack(anchor="center", pady=5)

    ttk.Progressbar(
        overall_card,
        length=300,
        value=avg_fail
    ).pack(pady=5)

    # 🔥 Subject-wise Risk Cards
    for sub, res in results.items():

        risk = res["risk_level"]

        if risk == "High":
            color = "#ef4444"
        elif risk == "Medium":
            color = "#f59e0b"
        else:
            color = "#22c55e"

        card = tk.Frame(container, bg="#1e293b", padx=15, pady=10)
        card.pack(fill="x", padx=20, pady=8)

        # Header row
        top_row = tk.Frame(card, bg="#1e293b")
        top_row.pack(fill="x")

        tk.Label(
            top_row,
            text=sub,
            fg="white",
            bg="#1e293b",
            font=("Segoe UI", 12, "bold")
        ).pack(side="left")

        tk.Label(
            top_row,
            text=risk,
            fg=color,
            bg="#1e293b",
            font=("Segoe UI", 10, "bold")
        ).pack(side="right")

        # Score
        tk.Label(
            card,
            text=f"Score: {round(res['predicted_score'], 2)}",
            fg="#cbd5f5",
            bg="#1e293b"
        ).pack(anchor="w", pady=2)

        # Progress bar (fail probability)
        ttk.Progressbar(
            card,
            length=250,
            value=res["fail_probability_%"]
        ).pack(pady=5)

        # Probabilities
        tk.Label(
            card,
            text=f"Fail: {res['fail_probability_%']}%   |   Pass: {res['pass_probability_%']}%",
            fg="#94a3b8",
            bg="#1e293b"
        ).pack(anchor="w")