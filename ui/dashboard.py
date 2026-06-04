from ui.layout import page
import tkinter as tk


def show_dashboard(app):
    f = page(app, "Dashboard")

    container = tk.Frame(f, bg="#0f172a")
    container.pack(fill="both", expand=True)

    # 🔥 Title Section
    header = tk.Frame(container, bg="#0f172a")
    header.pack(pady=30)

    tk.Label(
        header,
        text="📊 Student Dashboard",
        fg="white",
        bg="#0f172a",
        font=("Segoe UI", 20, "bold")
    ).pack()

    tk.Label(
        header,
        text="Analyze performance, risk & plan your studies",
        fg="#94a3b8",
        bg="#0f172a",
        font=("Segoe UI", 11)
    ).pack(pady=5)

    # 🔥 Cards Section
    cards_frame = tk.Frame(container, bg="#0f172a")
    cards_frame.pack(expand=True)

    # ✅ IMPORTANT: make grid responsive
    cards_frame.columnconfigure(0, weight=1)
    cards_frame.columnconfigure(1, weight=1)

    def create_card(title, desc, command, color):
        card = tk.Frame(cards_frame, bg="#1e293b", padx=20, pady=20)

        # Hover effect
        def on_enter(e):
            card.config(bg="#334155")

        def on_leave(e):
            card.config(bg="#1e293b")

        card.bind("<Enter>", on_enter)
        card.bind("<Leave>", on_leave)

        tk.Label(
            card,
            text=title,
            fg="white",
            bg="#1e293b",
            font=("Segoe UI", 14, "bold")
        ).pack(anchor="w")

        tk.Label(
            card,
            text=desc,
            fg="#94a3b8",
            bg="#1e293b",
            font=("Segoe UI", 10)
        ).pack(anchor="w", pady=5)

        # 🔥 Better button (full width)
        btn = tk.Button(
            card,
            text="Open",
            command=command,
            bg=color,
            fg="white",
            relief="flat",
            pady=8,
            cursor="hand2"
        )
        btn.pack(fill="x", pady=10)

        return card

    # 🔥 Create cards
    performance_card = create_card(
        "📈 Performance",
        "View subject scores & analytics",
        lambda: app.goto("performance"),
        "#3b82f6"
    )

    risk_card = create_card(
        "⚠️ Risk Analysis",
        "Check failure probability & risk level",
        lambda: app.goto("risk"),
        "#ef4444"
    )

    planner_card = create_card(
        "📅 Study Planner",
        "Generate weekly study plan",
        lambda: app.goto("planner"),
        "#22c55e"
    )

    # 🔥 Place cards (responsive)
    performance_card.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")
    risk_card.grid(row=0, column=1, padx=15, pady=15, sticky="nsew")
    planner_card.grid(row=1, column=0, columnspan=2,
                      padx=15, pady=15, sticky="nsew")
