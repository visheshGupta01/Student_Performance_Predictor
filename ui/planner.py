from ui.layout import page
import tkinter as tk
from prediction import build_weekly_plan
from ui.components import button


def show_planner(app):
    f = page(app, "Weekly Study Planner")

    # 🔥 Scrollable setup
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

    # 🔥 Mouse scroll
    def _on_mousewheel(event):
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    canvas.bind_all("<MouseWheel>", _on_mousewheel)

    container = scrollable_frame

    # 🔙 Back button
    button(container, "⬅ Back", lambda: app.goto("dashboard")).pack(pady=10)

    results = app.state.get("results", {})

    if not results:
        tk.Label(container, text="⚠️ Run prediction first",
                 fg="white", bg="#0f172a",
                 font=("Segoe UI", 12)).pack(pady=20)
        return

    # 🔹 Input section
    input_frame = tk.Frame(container, bg="#1e293b", padx=15, pady=10)
    input_frame.pack(fill="x", padx=20, pady=10)

    tk.Label(input_frame, text="Study hours per day:",
             fg="white", bg="#1e293b",
             font=("Segoe UI", 11)).pack(anchor="w")

    hours_entry = tk.Entry(input_frame, font=("Segoe UI", 11))
    hours_entry.insert(0, "4")
    hours_entry.pack(pady=5, fill="x")

    output_frame = tk.Frame(container, bg="#0f172a")
    output_frame.pack(fill="both", expand=True, padx=10, pady=10)

    def generate():
        for w in output_frame.winfo_children():
            w.destroy()

        try:
            hours = float(hours_entry.get())
        except:
            tk.Label(output_frame, text="❌ Invalid input",
                     fg="#ef4444", bg="#0f172a").pack()
            return

        weekly_plan = build_weekly_plan(results, hours)

        tk.Label(output_frame, text="📅 Weekly Plan",
                 fg="white", bg="#0f172a",
                 font=("Segoe UI", 16, "bold")).pack(pady=10)

        # 🔥 Days
        for day, subjects in weekly_plan.items():

            day_card = tk.Frame(output_frame, bg="#1e293b",
                                padx=15, pady=10)
            day_card.pack(fill="x", padx=10, pady=8)

            tk.Label(day_card, text=day,
                     fg="#38bdf8", bg="#1e293b",
                     font=("Segoe UI", 12, "bold")).pack(anchor="w")

            for sub, hrs in subjects.items():
                risk = results[sub]["risk_level"]

                if risk == "High":
                    color = "#ef4444"
                elif risk == "Medium":
                    color = "#f59e0b"
                else:
                    color = "#22c55e"

                tk.Label(
                    day_card,
                    text=f"• {sub} → {hrs} hrs",
                    fg=color,
                    bg="#1e293b",
                    font=("Segoe UI", 10)
                ).pack(anchor="w", pady=2)

    # 🔘 Generate button
    tk.Button(
        input_frame,
        text="Generate Weekly Plan",
        command=generate,
        bg="#3b82f6",
        fg="white",
        activebackground="#2563eb",
        relief="flat",
        padx=10,
        pady=5
    ).pack(pady=10, fill="x")
