import tkinter as tk
from storage import load_state

from ui.dashboard import show_dashboard
from ui.performance import show_performance
from ui.risk import show_risk
from ui.planner import show_planner


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        
        self.state = load_state()

        self.routes = {
            "dashboard": show_dashboard,
            "performance": show_performance,
            "risk": show_risk,
            "planner": show_planner
        }

        self.goto('dashboard')
    def clear(self):
        for w in self.winfo_children():
            w.destroy()

    def goto(self, page):
        self.clear()
        self.routes[page](self)


if __name__ == "__main__":
    print("🚀 Starting Student Performance Predictor")
    App().mainloop()
