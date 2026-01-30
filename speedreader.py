#!/usr/bin/env python3
import tkinter as tk

class SpeedReader:
    def __init__(self, root):
        self.root = root
        self.root.title("SpeedReader")
        self.root.geometry("800x450")
        self.root.minsize(600, 350)

        self.words = []
        self.current_index = 0
        self.is_playing = False
        self.wpm = 300
        self.dark_mode = True
        self.after_id = None

        self.themes = {
            "dark": {
                "bg": "#0f0f0f",
                "fg": "#888888",
                "fg_bright": "#e0e0e0",
                "accent": "#f59e0b",
                "surface": "#1a1a1a",
                "surface_hover": "#252525",
                "border": "#333333",
                "muted": "#555555"
            },
            "light": {
                "bg": "#f8f8f8",
                "fg": "#666666",
                "fg_bright": "#1a1a1a",
                "accent": "#d97706",
                "surface": "#ffffff",
                "surface_hover": "#f0f0f0",
                "border": "#dddddd",
                "muted": "#999999"
            }
        }

        self.setup_ui()
        self.apply_theme()
        self.bind_keys()

    def setup_ui(self):
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)

        self.display_frame = tk.Frame(self.main_frame, height=180)
        self.display_frame.pack(fill=tk.X, pady=(20, 10))
        self.display_frame.pack_propagate(False)

        self.focus_container = tk.Frame(self.display_frame)
        self.focus_container.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        self.arrow_up = tk.Label(self.focus_container, text="▼", font=("Arial", 14))
        self.arrow_up.pack()

        self.word_frame = tk.Frame(self.focus_container)
        self.word_frame.pack()

        self.before_label = tk.Label(self.word_frame, text="", font=("Consolas", 48))
        self.before_label.pack(side=tk.LEFT)

        self.orp_label = tk.Label(self.word_frame, text="", font=("Consolas", 48, "bold"))
        self.orp_label.pack(side=tk.LEFT)

        self.after_label = tk.Label(self.word_frame, text="", font=("Consolas", 48))
        self.after_label.pack(side=tk.LEFT)

        self.arrow_down = tk.Label(self.focus_container, text="▲", font=("Arial", 14))
        self.arrow_down.pack()

        self.progress_frame = tk.Frame(self.main_frame, height=6)
        self.progress_frame.pack(fill=tk.X, pady=(10, 5))

        self.progress_bg = tk.Canvas(self.progress_frame, height=6, highlightthickness=0)
        self.progress_bg.pack(fill=tk.X)

        self.word_count_label = tk.Label(self.main_frame, text="", font=("Segoe UI", 9))
        self.word_count_label.pack()

        self.controls_frame = tk.Frame(self.main_frame)
        self.controls_frame.pack(pady=(20, 10))

        self.btn_clipboard = tk.Button(self.controls_frame, text="📋 Paste", command=self.load_clipboard,
                                       font=("Segoe UI", 10), width=10, relief=tk.FLAT, cursor="hand2")
        self.btn_clipboard.pack(side=tk.LEFT, padx=3)

        self.btn_new = tk.Button(self.controls_frame, text="📝 New", command=self.open_input_dialog,
                                 font=("Segoe UI", 10), width=8, relief=tk.FLAT, cursor="hand2")
        self.btn_new.pack(side=tk.LEFT, padx=3)

        tk.Frame(self.controls_frame, width=30).pack(side=tk.LEFT)

        self.btn_start = tk.Button(self.controls_frame, text="⏮", command=self.skip_to_start,
                                   font=("Segoe UI", 12), width=3, relief=tk.FLAT, cursor="hand2")
        self.btn_start.pack(side=tk.LEFT, padx=2)

        self.btn_back = tk.Button(self.controls_frame, text="◀", command=self.prev_word,
                                  font=("Segoe UI", 12), width=3, relief=tk.FLAT, cursor="hand2")
        self.btn_back.pack(side=tk.LEFT, padx=2)

        self.btn_play = tk.Button(self.controls_frame, text="▶", command=self.toggle_play,
                                  font=("Segoe UI", 12), width=5, relief=tk.FLAT, cursor="hand2")
        self.btn_play.pack(side=tk.LEFT, padx=2)

        self.btn_forward = tk.Button(self.controls_frame, text="▶", command=self.next_word,
                                     font=("Segoe UI", 12), width=3, relief=tk.FLAT, cursor="hand2")
        self.btn_forward.pack(side=tk.LEFT, padx=2)

        self.btn_end = tk.Button(self.controls_frame, text="⏭", command=self.skip_to_end,
                                 font=("Segoe UI", 12), width=3, relief=tk.FLAT, cursor="hand2")
        self.btn_end.pack(side=tk.LEFT, padx=2)

        tk.Frame(self.controls_frame, width=30).pack(side=tk.LEFT)

        self.btn_theme = tk.Button(self.controls_frame, text="◐", command=self.toggle_theme,
                                   font=("Segoe UI", 12), width=3, relief=tk.FLAT, cursor="hand2")
        self.btn_theme.pack(side=tk.LEFT, padx=3)

        self.speed_frame = tk.Frame(self.main_frame)
        self.speed_frame.pack(fill=tk.X, pady=(10, 0))

        self.speed_label = tk.Label(self.speed_frame, text="300 WPM", font=("Segoe UI", 10))
        self.speed_label.pack(side=tk.LEFT)

        self.speed_slider = tk.Scale(
            self.speed_frame,
            from_=100,
            to=1000,
            orient=tk.HORIZONTAL,
            command=self.on_speed_change,
            showvalue=False,
            sliderlength=20,
            width=12,
            bd=0,
            highlightthickness=0
        )
        self.speed_slider.set(300)
        self.speed_slider.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 0))

        self.hint_label = tk.Label(self.main_frame, text="V = paste  •  Space = play/pause  •  ←→ = step  •  ↑↓ = speed",
                                   font=("Segoe UI", 8))
        self.hint_label.pack(side=tk.BOTTOM, pady=(10, 0))

        self.display_word("")

    def bind_keys(self):
        self.root.bind("<v>", lambda e: self.load_clipboard())
        self.root.bind("<V>", lambda e: self.load_clipboard())
        self.root.bind("<space>", lambda e: self.toggle_play())
        self.root.bind("<Left>", lambda e: self.prev_word())
        self.root.bind("<Right>", lambda e: self.next_word())
        self.root.bind("<Up>", lambda e: self.increase_speed())
        self.root.bind("<Down>", lambda e: self.decrease_speed())
        self.root.bind("<Home>", lambda e: self.skip_to_start())
        self.root.bind("<End>", lambda e: self.skip_to_end())

    def apply_theme(self):
        theme = self.themes["dark" if self.dark_mode else "light"]

        self.root.configure(bg=theme["bg"])
        self.main_frame.configure(bg=theme["bg"])
        self.display_frame.configure(bg=theme["bg"])
        self.focus_container.configure(bg=theme["bg"])
        self.word_frame.configure(bg=theme["bg"])
        self.controls_frame.configure(bg=theme["bg"])
        self.speed_frame.configure(bg=theme["bg"])
        self.progress_frame.configure(bg=theme["bg"])

        self.arrow_up.configure(bg=theme["bg"], fg=theme["accent"])
        self.arrow_down.configure(bg=theme["bg"], fg=theme["accent"])

        self.before_label.configure(bg=theme["bg"], fg=theme["fg_bright"])
        self.orp_label.configure(bg=theme["bg"], fg=theme["accent"])
        self.after_label.configure(bg=theme["bg"], fg=theme["fg_bright"])

        self.word_count_label.configure(bg=theme["bg"], fg=theme["muted"])
        self.speed_label.configure(bg=theme["bg"], fg=theme["fg_bright"])
        self.speed_slider.configure(bg=theme["bg"], fg=theme["fg"], troughcolor=theme["surface"],
                                    activebackground=theme["accent"])
        self.hint_label.configure(bg=theme["bg"], fg=theme["muted"])

        btn_style = {"bg": theme["surface"], "fg": theme["fg_bright"],
                     "activebackground": theme["surface_hover"], "activeforeground": theme["fg_bright"]}

        for btn in [self.btn_clipboard, self.btn_new, self.btn_start, self.btn_back,
                    self.btn_play, self.btn_forward, self.btn_end, self.btn_theme]:
            btn.configure(**btn_style)

        self.btn_play.configure(bg=theme["accent"], fg="#ffffff",
                                activebackground=theme["accent"], activeforeground="#ffffff")

        self.update_progress()

    def toggle_theme(self):
        self.dark_mode = not self.dark_mode
        self.apply_theme()

    def get_orp_index(self, word):
        length = len(word)
        if length <= 1:
            return 0
        elif length <= 5:
            return 1
        elif length <= 9:
            return 2
        elif length <= 13:
            return 3
        else:
            return 4

    def display_word(self, word):
        if not word:
            self.before_label.configure(text="")
            self.orp_label.configure(text="Ready")
            self.after_label.configure(text="")
            return

        orp_idx = self.get_orp_index(word)
        before = word[:orp_idx]
        orp_char = word[orp_idx] if orp_idx < len(word) else ""
        after = word[orp_idx + 1:] if orp_idx + 1 < len(word) else ""

        self.before_label.configure(text=before)
        self.orp_label.configure(text=orp_char)
        self.after_label.configure(text=after)

    def update_progress(self):
        theme = self.themes["dark" if self.dark_mode else "light"]
        self.progress_bg.delete("all")

        canvas_width = self.progress_bg.winfo_width()
        if canvas_width <= 1:
            canvas_width = 500

        self.progress_bg.configure(bg=theme["surface"])
        self.progress_bg.create_rectangle(0, 0, canvas_width, 6, fill=theme["surface"], outline="")

        if self.words:
            progress = self.current_index / max(1, len(self.words) - 1) if len(self.words) > 1 else 0
            fill_width = int(canvas_width * progress)
            if fill_width > 0:
                self.progress_bg.create_rectangle(0, 0, fill_width, 6, fill=theme["accent"], outline="")
            self.word_count_label.configure(text=f"{self.current_index + 1} / {len(self.words)}")
        else:
            self.word_count_label.configure(text="")

    def load_clipboard(self):
        text = self.root.clipboard_get()
        self.load_text(text)
        self.play()

    def open_input_dialog(self):
        self.pause()

        dialog = tk.Toplevel(self.root)
        dialog.title("Enter Text")
        dialog.geometry("500x350")
        dialog.transient(self.root)
        dialog.grab_set()

        theme = self.themes["dark" if self.dark_mode else "light"]
        dialog.configure(bg=theme["bg"])

        title = tk.Label(dialog, text="Paste or type text to read:", bg=theme["bg"],
                        fg=theme["fg_bright"], font=("Segoe UI", 11))
        title.pack(pady=(15, 10), padx=15, anchor=tk.W)

        text_widget = tk.Text(dialog, wrap=tk.WORD, font=("Segoe UI", 11),
                             bg=theme["surface"], fg=theme["fg_bright"],
                             insertbackground=theme["accent"], relief=tk.FLAT,
                             padx=10, pady=10)
        text_widget.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 10))

        def submit():
            text = text_widget.get("1.0", tk.END).strip()
            dialog.destroy()
            if text:
                self.load_text(text)
                self.play()

        btn_frame = tk.Frame(dialog, bg=theme["bg"])
        btn_frame.pack(fill=tk.X, padx=15, pady=(0, 15))

        submit_btn = tk.Button(btn_frame, text="Start Reading", command=submit,
                              bg=theme["accent"], fg="#ffffff", font=("Segoe UI", 10),
                              relief=tk.FLAT, padx=15, pady=5, cursor="hand2")
        submit_btn.pack(side=tk.RIGHT)

        text_widget.focus_set()
        dialog.bind("<Control-Return>", lambda e: submit())

    def load_text(self, text):
        self.words = text.split()
        self.current_index = 0
        self.update_progress()
        if self.words:
            self.display_word(self.words[0])
        else:
            self.display_word("")

    def play(self):
        if not self.words:
            return
        self.is_playing = True
        self.btn_play.configure(text="⏸")
        self.schedule_next_word()

    def pause(self):
        self.is_playing = False
        self.btn_play.configure(text="▶")
        if self.after_id:
            self.root.after_cancel(self.after_id)
            self.after_id = None

    def toggle_play(self):
        if self.is_playing:
            self.pause()
        else:
            self.play()

    def schedule_next_word(self):
        if not self.is_playing or not self.words:
            return
        delay = int(60000 / self.wpm)
        self.after_id = self.root.after(delay, self.advance_word)

    def advance_word(self):
        if not self.is_playing:
            return

        self.current_index += 1
        if self.current_index >= len(self.words):
            self.current_index = len(self.words) - 1
            self.pause()
            return

        self.display_word(self.words[self.current_index])
        self.update_progress()
        self.schedule_next_word()

    def prev_word(self):
        if not self.words:
            return
        self.current_index = max(0, self.current_index - 1)
        self.display_word(self.words[self.current_index])
        self.update_progress()

    def next_word(self):
        if not self.words:
            return
        self.current_index = min(len(self.words) - 1, self.current_index + 1)
        self.display_word(self.words[self.current_index])
        self.update_progress()

    def skip_to_start(self):
        if not self.words:
            return
        self.current_index = 0
        self.display_word(self.words[0])
        self.update_progress()

    def skip_to_end(self):
        if not self.words:
            return
        self.current_index = len(self.words) - 1
        self.display_word(self.words[self.current_index])
        self.update_progress()

    def on_speed_change(self, value):
        self.wpm = int(float(value))
        self.speed_label.configure(text=f"{self.wpm} WPM")

    def increase_speed(self):
        new_speed = min(1000, self.wpm + 25)
        self.speed_slider.set(new_speed)

    def decrease_speed(self):
        new_speed = max(100, self.wpm - 25)
        self.speed_slider.set(new_speed)


if __name__ == "__main__":
    root = tk.Tk()
    app = SpeedReader(root)
    root.mainloop()
