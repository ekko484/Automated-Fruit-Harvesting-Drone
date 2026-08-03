"""
launcher_laptop.py
--------------------
Main Control Interface for the AgriDrone System — LAPTOP DEMO VERSION.
Launches the laptop-compatible harvesting and spraying modules.
"""

import tkinter as tk
from tkinter import font as tkfont
import threading
import sys
import os

# Ensure we are in the project directory
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(SCRIPT_DIR)

# Import the laptop-compatible modules
try:
    import harvesting_module_laptop
    import spraying_module_laptop
except ImportError as e:
    print(f"Error importing laptop modules: {e}")
    sys.exit(1)

# =============================================================================
# COLOUR PALETTE
# =============================================================================
BG_COLOR       = "#0d1117"
CARD_COLOR     = "#161b22"
ACCENT_GREEN   = "#2ea043"
ACCENT_BLUE    = "#58a6ff"
ACCENT_RED     = "#da3633"
TEXT_PRIMARY   = "#e6edf3"
TEXT_SECONDARY = "#8b949e"
TEXT_WARN      = "#f0883e"
BORDER_COLOR   = "#30363d"

# =============================================================================
# APPLICATION
# =============================================================================
class FarmSystemLauncherLaptop(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("AgriDrone Control — Laptop Demo")
        self.geometry("700x520")
        self.minsize(600, 460)
        self.configure(bg=BG_COLOR)
        self.resizable(True, True)

        self._stop_event = threading.Event()
        self._worker_thread = None
        self._current_mode = None

        self._build_ui()
        self.protocol("WM_DELETE_WINDOW", self._on_close)

    def _build_ui(self):
        title_font   = tkfont.Font(family="Helvetica", size=22, weight="bold")
        sub_font     = tkfont.Font(family="Helvetica", size=11)
        btn_font     = tkfont.Font(family="Helvetica", size=13, weight="bold")
        label_font   = tkfont.Font(family="Helvetica", size=10)
        status_font  = tkfont.Font(family="Helvetica", size=11, weight="bold")
        log_font     = tkfont.Font(family="Courier New", size=9)

        # Header
        hdr = tk.Frame(self, bg=BG_COLOR)
        hdr.pack(fill="x", padx=30, pady=(28, 0))
        tk.Label(hdr, text="💻  AgriDrone Laptop Demo",
                 bg=BG_COLOR, fg=TEXT_PRIMARY, font=title_font, anchor="w").pack(fill="x")
        tk.Label(hdr, text="Software Demonstration Mode (using Webcam)",
                 bg=BG_COLOR, fg=TEXT_SECONDARY, font=sub_font, anchor="w").pack(fill="x", pady=(4, 0))

        tk.Frame(self, bg=BORDER_COLOR, height=1).pack(fill="x", padx=30, pady=14)

        # Operation cards
        cards = tk.Frame(self, bg=BG_COLOR)
        cards.pack(fill="x", padx=30)
        cards.columnconfigure(0, weight=1)
        cards.columnconfigure(1, weight=1)

        # Card 1 — Fruit Harvesting
        c1 = tk.Frame(cards, bg=CARD_COLOR, highlightbackground=BORDER_COLOR,
                      highlightthickness=1, padx=16, pady=16)
        c1.grid(row=0, column=0, padx=(0, 8), sticky="nsew")
        tk.Label(c1, text="🍎  Fruit Harvesting", bg=CARD_COLOR, fg=TEXT_PRIMARY,
                 font=btn_font, anchor="w").pack(fill="x")
        tk.Label(c1, text="Detects ripe Mango, Guava & Apple.\nSimulates robotic arm activation.",
                 bg=CARD_COLOR, fg=TEXT_SECONDARY, font=label_font,
                 anchor="w", justify="left").pack(fill="x", pady=(6, 12))
        self.harvest_btn = tk.Button(
            c1, text="▶  Start Harvesting",
            bg=ACCENT_GREEN, fg="white", font=btn_font,
            relief="flat", padx=10, pady=8, cursor="hand2",
            activebackground="#3fb950", activeforeground="white",
            command=self._start_harvesting)
        self.harvest_btn.pack(fill="x")

        # Card 2 — Pesticide Spraying
        c2 = tk.Frame(cards, bg=CARD_COLOR, highlightbackground=BORDER_COLOR,
                      highlightthickness=1, padx=16, pady=16)
        c2.grid(row=0, column=1, padx=(8, 0), sticky="nsew")
        tk.Label(c2, text="🌿  Pesticide Spraying", bg=CARD_COLOR, fg=TEXT_PRIMARY,
                 font=btn_font, anchor="w").pack(fill="x")
        tk.Label(c2, text="Detects leaf diseases and simulates\nautomatic pesticide spraying.",
                 bg=CARD_COLOR, fg=TEXT_SECONDARY, font=label_font,
                 anchor="w", justify="left").pack(fill="x", pady=(6, 12))
        self.spray_btn = tk.Button(
            c2, text="▶  Start Spraying",
            bg=ACCENT_BLUE, fg="white", font=btn_font,
            relief="flat", padx=10, pady=8, cursor="hand2",
            activebackground="#79c0ff", activeforeground="white",
            command=self._start_spraying)
        self.spray_btn.pack(fill="x")

        # Status bar
        sf = tk.Frame(self, bg=CARD_COLOR, highlightbackground=BORDER_COLOR, highlightthickness=1)
        sf.pack(fill="x", padx=30, pady=14)
        si = tk.Frame(sf, bg=CARD_COLOR, padx=14, pady=10)
        si.pack(fill="x")
        tk.Label(si, text="STATUS", bg=CARD_COLOR, fg=TEXT_SECONDARY, font=label_font).pack(side="left", padx=(0, 10))
        self.status_dot = tk.Label(si, text="●", bg=CARD_COLOR, fg="#3fb950", font=status_font)
        self.status_dot.pack(side="left")
        self.status_label = tk.Label(si, text="  Ready — No model loaded",
                                     bg=CARD_COLOR, fg=TEXT_PRIMARY, font=status_font)
        self.status_label.pack(side="left")
        self.stop_btn = tk.Button(
            si, text="⏹  Stop Operation",
            bg=ACCENT_RED, fg="white", font=label_font,
            relief="flat", padx=12, pady=4, cursor="hand2",
            activebackground="#f85149", activeforeground="white",
            state="disabled", command=self._stop_operation)
        self.stop_btn.pack(side="right")

        # Log console
        lf = tk.Frame(self, bg=BG_COLOR)
        lf.pack(fill="both", expand=True, padx=30, pady=(0, 20))
        tk.Label(lf, text="Console Output", bg=BG_COLOR, fg=TEXT_SECONDARY,
                 font=label_font, anchor="w").pack(fill="x")
        tf = tk.Frame(lf, bg=BORDER_COLOR, padx=1, pady=1)
        tf.pack(fill="both", expand=True, pady=(4, 0))
        self.log_box = tk.Text(tf, bg="#010409", fg="#8b949e", font=log_font,
                               relief="flat", state="disabled", wrap="word", height=7)
        sb = tk.Scrollbar(tf, command=self.log_box.yview, bg=BG_COLOR, troughcolor=CARD_COLOR)
        self.log_box.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.log_box.pack(side="left", fill="both", expand=True, padx=6, pady=6)

        self._log("Laptop Demo System initialised.")
        self._log("Using laptop webcam for demonstration.")

    def _log(self, msg: str):
        self.log_box.configure(state="normal")
        self.log_box.insert("end", f"» {msg}\n")
        self.log_box.see("end")
        self.log_box.configure(state="disabled")
        print(msg)

    def _set_running(self, mode: str):
        self._current_mode = mode
        self.harvest_btn.configure(state="disabled")
        self.spray_btn.configure(state="disabled")
        self.stop_btn.configure(state="normal", text="⏹  Stop Operation")
        self.status_dot.configure(fg=TEXT_WARN)
        labels = {
            "harvesting": ("  ● Demo Running — Fruit Harvesting", TEXT_WARN),
            "spraying":   ("  ● Demo Running — Pesticide Spraying", ACCENT_BLUE),
        }
        text, color = labels.get(mode, ("  ● Running", TEXT_WARN))
        self.status_label.configure(text=text, fg=color)

    def _set_idle(self):
        self._current_mode = None
        self.harvest_btn.configure(state="normal")
        self.spray_btn.configure(state="normal")
        self.stop_btn.configure(state="disabled", text="⏹  Stop Operation")
        self.status_dot.configure(fg="#3fb950")
        self.status_label.configure(text="  Ready — No model loaded", fg=TEXT_PRIMARY)

    def _start_module(self, module, mode_name: str):
        if self._worker_thread and self._worker_thread.is_alive():
            self._log("A module is already running. Stop it first.")
            return

        self._stop_event.clear()
        self._set_running(mode_name)
        self._log(f"Starting {mode_name} demo...")

        def _run():
            try:
                module.run(self._stop_event)
            except Exception as exc:
                self.after(0, self._log, f"ERROR in {mode_name}: {exc}")
            finally:
                self.after(0, self._on_finished)

        self._worker_thread = threading.Thread(target=_run, daemon=True)
        self._worker_thread.start()

    def _on_finished(self):
        self._log("Module stopped. System is idle.")
        self._set_idle()

    def _start_harvesting(self):
        self._start_module(harvesting_module_laptop, "harvesting")

    def _start_spraying(self):
        self._start_module(spraying_module_laptop, "spraying")

    def _stop_operation(self):
        self._log("Stop requested — closing video window...")
        self._stop_event.set()
        self.stop_btn.configure(state="disabled", text="Stopping...")

    def _on_close(self):
        self._log("Shutting down...")
        self._stop_event.set()
        if self._worker_thread and self._worker_thread.is_alive():
            self._worker_thread.join(timeout=2)
        self.destroy()
        sys.exit(0)

if __name__ == "__main__":
    app = FarmSystemLauncherLaptop()
    app.mainloop()
