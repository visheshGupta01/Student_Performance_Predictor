from ui.layout import page
from ui.components import *
from prediction import predict_from_ui
from storage import save_state
import tkinter as tk


def show_performance(app):
    f = page(app, "Performance Dashboard")
    f.configure(bg="#0f0f0f")

    # 🌟 TOP BAR
    top = tk.Frame(f, bg="#0f0f0f")
    top.pack(fill="x", pady=10, padx=15)

    tk.Button(
        top,
        text="⬅ Back",
        command=lambda: app.goto("dashboard"),
        bg="#1c1c1c",
        fg="white",
        relief="flat",
        padx=10
    ).pack(side="left")

    tk.Label(
        top,
        text="📊 Performance Dashboard",
        font=("Helvetica", 18, "bold"),
        fg="#2ecc71",
        bg="#0f0f0f"
    ).pack(side="left", padx=20)

    # 📋 MAIN CONTAINER
    container = tk.Frame(f, bg="#121212")
    container.pack(fill="both", expand=True, padx=20, pady=10)

    subjects = ["DE", "DSA", "Python", "AIML", "Maths", "Physics", "EVS"]
    entries = {}

    # 📊 TABLE FRAME
    table = tk.Frame(container, bg="#1a1a1a")
    table.pack(fill="x", pady=10, padx=10)

    headers = ["Subject", "Mid", "Attendance", "Internals", "Study Hours"]

    # 🔹 HEADER ROW
    for col, h in enumerate(headers):
        tk.Label(
            table,
            text=h,
            bg="#2ecc71",
            fg="black",
            font=("Helvetica", 10, "bold"),
            width=15,
            pady=6
        ).grid(row=0, column=col, padx=3, pady=3)

    # 🔹 INPUT ROWS
    def styled_entry():
        return tk.Entry(
            table,
            bg="#2b2b2b",
            fg="white",
            insertbackground="white",
            relief="flat",
            width=12
        )

    for i, sub in enumerate(subjects, start=1):
        tk.Label(
            table,
            text=sub,
            fg="white",
            bg="#1a1a1a",
            width=15
        ).grid(row=i, column=0, padx=3, pady=6)

        mid = styled_entry()
        mid.insert(0, "60")
        mid.grid(row=i, column=1, pady=6)

        att = styled_entry()
        att.insert(0, "75")  # manual default
        att.grid(row=i, column=2, pady=6)

        internal = styled_entry()
        internal.insert(0, "60")
        internal.grid(row=i, column=3, pady=6)

        study = styled_entry()
        study.insert(0, "4")
        study.grid(row=i, column=4, pady=6)

        entries[sub] = (mid, att, internal, study)

    # 🎛 BUTTON BAR
    btn_bar = tk.Frame(container, bg="#121212")
    btn_bar.pack(pady=15)

    result_frame = tk.Frame(container, bg="#1a1a1a", bd=1)
    result_frame.pack(fill="x", padx=10, pady=10)

    # 🔧 FUNCTIONS
    def reset():
        for sub, (mid, att, internal, study) in entries.items():
            mid.delete(0, tk.END)
            att.delete(0, tk.END)
            internal.delete(0, tk.END)
            study.delete(0, tk.END)

    def autofill():
        for sub, (mid, att, internal, study) in entries.items():
            mid.delete(0, tk.END)
            mid.insert(0, "60")

            att.delete(0, tk.END)
            att.insert(0, "75")

            internal.delete(0, tk.END)
            internal.insert(0, "60")

            study.delete(0, tk.END)
            study.insert(0, "4")

    def predict():
        for w in result_frame.winfo_children():
            w.destroy()

        student_data = {}

        try:
            for sub, (mid, att, internal, study) in entries.items():
                student_data[sub] = (
                    float(mid.get()),
                    float(att.get()),
                    float(internal.get()),
                    float(study.get())
                )
        except:
            tk.Label(
                result_frame,
                text="❌ Invalid input",
                fg="red",
                bg="#1a1a1a"
            ).pack(pady=10)
            return

        results, sgpa = predict_from_ui(student_data)

        app.state["results"] = results
        app.state["sgpa"] = sgpa
        save_state(app.state)

        # 🎓 SGPA CARD
        tk.Label(
            result_frame,
            text=f"🎓 SGPA: {sgpa}",
            font=("Helvetica", 16, "bold"),
            fg="#2ecc71",
            bg="#1a1a1a"
        ).pack(pady=10)

        # 📊 SUBJECT RESULTS
        for sub, res in results.items():
            row = tk.Frame(result_frame, bg="#1a1a1a")
            row.pack(fill="x", padx=15, pady=5)

            tk.Label(
                row,
                text=sub,
                fg="white",
                bg="#1a1a1a",
                width=10
            ).pack(side="left")

            bar_bg = tk.Frame(row, bg="#2b2b2b", height=10)
            bar_bg.pack(side="left", fill="x", expand=True, padx=10)

            width = int(res["predicted_score"])
            color = "#e74c3c" if res["risk_level"] == "High" else "#2ecc71"

            tk.Frame(
                bar_bg,
                bg=color,
                width=width,
                height=10
            ).pack(side="left")

            tk.Label(
                row,
                text=res["risk_level"],
                fg=color,
                bg="#1a1a1a"
            ).pack(side="right")

    # 🔘 BUTTONS
    tk.Button(
        btn_bar,
        text="🔍 Predict",
        command=predict,
        bg="#2ecc71",
        fg="black",
        font=("Helvetica", 11, "bold"),
        padx=15,
        pady=5
    ).pack(side="left", padx=10)

    tk.Button(
        btn_bar,
        text="♻ Reset",
        command=reset,
        bg="#1c1c1c",
        fg="white",
        padx=15,
        pady=5
    ).pack(side="left", padx=10)

    tk.Button(
        btn_bar,
        text="⚡ Autofill",
        command=autofill,
        bg="#1c1c1c",
        fg="white",
        padx=15,
        pady=5
    ).pack(side="left", padx=10)