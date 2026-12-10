import time
import tkinter as tk


BACKGROUND = "#101426"
CARD = "#1b2138"
MUTED = "#929bb8"
TEXT = "#f4f6ff"
ACCENT = "#54e2c2"
PURPLE = "#a78bfa"


class CountdownTimerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Focus Timer")
        self.root.geometry("460x620")
        self.root.resizable(False, False)
        self.root.configure(bg=BACKGROUND)

        self.mode = "idle"
        self.remaining = 0
        self.total = 0
        self.deadline = 0.0
        self.after_id = None

        self._build_ui()
        self._draw_timer(0, 0)

    def _build_ui(self):
        tk.Label(
            self.root,
            text="FOCUS TIMER",
            font=("Segoe UI", 11, "bold"),
            fg=ACCENT,
            bg=BACKGROUND,
        ).pack(pady=(28, 4))

        tk.Label(
            self.root,
            text="Make every minute count.",
            font=("Segoe UI", 12),
            fg=MUTED,
            bg=BACKGROUND,
        ).pack()

        self.canvas = tk.Canvas(
            self.root,
            width=280,
            height=280,
            bg=BACKGROUND,
            highlightthickness=0,
        )
        self.canvas.pack(pady=(20, 12))

        self.status_label = tk.Label(
            self.root,
            text="READY WHEN YOU ARE",
            font=("Segoe UI", 9, "bold"),
            fg=MUTED,
            bg=BACKGROUND,
        )
        self.status_label.pack(pady=(0, 18))

        input_card = tk.Frame(self.root, bg=CARD, padx=20, pady=14)
        input_card.pack()

        tk.Label(
            input_card,
            text="SET YOUR TIME",
            font=("Segoe UI", 9, "bold"),
            fg=MUTED,
            bg=CARD,
        ).grid(row=0, column=0, columnspan=3, pady=(0, 10))

        self.minutes_var = tk.StringVar(value="05")
        self.seconds_var = tk.StringVar(value="00")
        validate_digits = (self.root.register(self._is_digit_input), "%P")
        self.minute_entry = self._make_entry(
            input_card, self.minutes_var, validate_digits
        )
        self.minute_entry.grid(row=1, column=0)

        tk.Label(
            input_card, text=":", font=("Segoe UI", 22, "bold"), fg=TEXT, bg=CARD
        ).grid(row=1, column=1, padx=8)

        self.second_entry = self._make_entry(
            input_card, self.seconds_var, validate_digits
        )
        self.second_entry.grid(row=1, column=2)

        tk.Label(
            input_card,
            text="MINUTES",
            font=("Segoe UI", 8, "bold"),
            fg=MUTED,
            bg=CARD,
        ).grid(row=2, column=0, pady=(7, 0))
        tk.Label(
            input_card,
            text="SECONDS",
            font=("Segoe UI", 8, "bold"),
            fg=MUTED,
            bg=CARD,
        ).grid(row=2, column=2, pady=(7, 0))

        buttons = tk.Frame(self.root, bg=BACKGROUND)
        buttons.pack(pady=20)

        self.start_button = tk.Button(
            buttons,
            text="Start",
            command=self.start,
            font=("Segoe UI", 11, "bold"),
            fg=BACKGROUND,
            bg=ACCENT,
            activebackground="#76f0d4",
            activeforeground=BACKGROUND,
            relief="flat",
            bd=0,
            width=13,
            pady=11,
            cursor="hand2",
        )
        self.start_button.grid(row=0, column=0, padx=6)

        self.stop_button = tk.Button(
            buttons,
            text="Stop",
            command=self.stop,
            font=("Segoe UI", 11, "bold"),
            fg=BACKGROUND,
            bg="#ff7b8a",
            activebackground="#ff99a3",
            activeforeground=BACKGROUND,
            relief="flat",
            bd=0,
            width=10,
            pady=11,
            cursor="hand2",
        )
        self.stop_button.grid(row=0, column=1, padx=6)

        self.reset_button = tk.Button(
            buttons,
            text="Reset",
            command=self.reset,
            font=("Segoe UI", 11, "bold"),
            fg=TEXT,
            bg=CARD,
            activebackground="#2a3352",
            activeforeground=TEXT,
            relief="flat",
            bd=0,
            width=10,
            pady=11,
            cursor="hand2",
        )
        self.reset_button.grid(row=0, column=2, padx=6)

    def _make_entry(self, parent, variable, validate_command):
        return tk.Entry(
            parent,
            textvariable=variable,
            validate="key",
            validatecommand=validate_command,
            font=("Segoe UI", 20, "bold"),
            fg=TEXT,
            bg="#272e49",
            insertbackground=ACCENT,
            justify="center",
            relief="flat",
            width=4,
            bd=0,
        )

    @staticmethod
    def _is_digit_input(value):
        return value.isdigit() or value == ""

    def _draw_timer(self, seconds, progress):
        self.canvas.delete("all")
        self.canvas.create_oval(
            20, 20, 260, 260, outline="#272e49", width=12
        )
        if progress > 0:
            self.canvas.create_arc(
                20,
                20,
                260,
                260,
                start=90,
                extent=-360 * progress,
                style="arc",
                outline=ACCENT,
                width=12,
            )

        minutes, seconds_part = divmod(max(0, seconds), 60)
        self.canvas.create_text(
            140,
            124,
            text=f"{minutes:02d}:{seconds_part:02d}",
            font=("Segoe UI", 38, "bold"),
            fill=TEXT,
        )
        self.canvas.create_text(
            140,
            166,
            text="TIME REMAINING",
            font=("Segoe UI", 9, "bold"),
            fill=MUTED,
        )

    def start(self):
        if self.mode == "running":
            return

        if self.mode == "paused":
            self.deadline = time.monotonic() + self.remaining
            self._set_running()
            self._tick()
            return

        try:
            minutes = int(self.minutes_var.get() or "0")
            seconds = int(self.seconds_var.get() or "0")
        except ValueError:
            self.status_label.config(text="ENTER A VALID TIME", fg="#ff7b8a")
            return

        if seconds > 59:
            self.status_label.config(text="SECONDS MUST BE 00-59", fg="#ff7b8a")
            return

        self.total = minutes * 60 + seconds
        if self.total <= 0:
            self.status_label.config(text="SET A TIME GREATER THAN ZERO", fg="#ff7b8a")
            return

        self.remaining = self.total
        self.deadline = time.monotonic() + self.remaining
        self._set_running()
        self._tick()

    def _set_running(self):
        self.mode = "running"
        self.start_button.config(text="Start", bg=ACCENT, activebackground="#76f0d4")
        self.status_label.config(text="YOU'RE IN THE ZONE", fg=ACCENT)
        self._set_inputs_enabled(False)

    def stop(self):
        if self.mode != "running":
            return
        self.remaining = max(0, self.deadline - time.monotonic())
        self.mode = "paused"
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None
        self.status_label.config(text="TIMER STOPPED - PRESS START TO RESUME", fg=PURPLE)
        self._draw_timer(int(self.remaining + 0.999), self._progress())

    def reset(self):
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None
        self.mode = "idle"
        self.remaining = 0
        self.total = 0
        self.start_button.config(text="Start", bg=ACCENT, activebackground="#76f0d4")
        self.status_label.config(text="READY WHEN YOU ARE", fg=MUTED)
        self._set_inputs_enabled(True)
        self._draw_timer(0, 0)

    def _set_inputs_enabled(self, enabled):
        state = "normal" if enabled else "disabled"
        self.minute_entry.config(state=state)
        self.second_entry.config(state=state)

    def _progress(self):
        if self.total <= 0:
            return 0
        return max(0, min(1, self.remaining / self.total))

    def _tick(self):
        if self.mode != "running":
            return

        self.remaining = max(0, self.deadline - time.monotonic())
        if self.remaining <= 0:
            self.remaining = 0
            self.mode = "finished"
            self.after_id = None
            self.start_button.config(text="Start", bg=ACCENT)
            self.status_label.config(text="TIME'S UP - NICE WORK!", fg=ACCENT)
            self._set_inputs_enabled(True)
            self._draw_timer(0, 0)
            self.root.bell()
            return

        self._draw_timer(int(self.remaining + 0.999), self._progress())
        self.after_id = self.root.after(100, self._tick)


def main():
    root = tk.Tk()
    CountdownTimerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
