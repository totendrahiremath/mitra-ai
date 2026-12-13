import math
import time
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

# MITRA Emerald Chat design system — deep forest surfaces and vivid green accents.
COLOR_BG = "#07140E"
COLOR_CARD = "#0D2117"
COLOR_CARD_BORDER = "#1D4932"
COLOR_TEXT_MAIN = "#ECFDF3"
COLOR_TEXT_MUTED = "#91B7A0"
COLOR_ACCENT_CYAN = "#4ADE80"
COLOR_ACCENT_PURPLE = "#22C55E"
COLOR_ACCENT_PINK = "#86EFAC"
COLOR_ACCENT_BLUE = "#A3E635"

class SiriOrbCanvas(tk.Canvas):
    """
    Animated Canvas rendering a multi-layered, glowing Siri / Apple Intelligence orb
    with fluid breathing, ripple waves, orbital spin, and equalizer soundwaves.
    """
    def __init__(self, master, width=280, height=200, **kwargs):
        kwargs.setdefault("bg", COLOR_BG)
        kwargs.setdefault("highlightthickness", 0)
        super().__init__(master, width=width, height=height, **kwargs)
        self.width = width
        self.height = height
        self.cx = width // 2
        self.cy = height // 2
        self.state = "IDLE"  # IDLE, LISTENING, PROCESSING, SPEAKING
        self.frame = 0
        self.running = True
        self._animate()

    def set_state(self, state: str):
        self.state = state

    def _animate(self):
        if not self.running:
            return

        self.delete("all")
        self.frame += 1
        f = self.frame

        cx, cy = self.cx, self.cy

        if self.state == "LISTENING":
            # Expanding radiant ripple waves
            for i in range(3):
                wave_phase = (f * 3 + i * 35) % 100
                r = 45 + wave_phase * 0.75
                color = COLOR_ACCENT_CYAN if i % 2 == 0 else COLOR_ACCENT_PINK
                self.create_oval(cx - r, cy - r, cx + r, cy + r, outline=color, width=2)

            # Central pulsating listening core
            base_r = 40 + math.sin(f * 0.2) * 8
            self.create_oval(cx - base_r, cy - base_r, cx + base_r, cy + base_r, fill="#123D28", outline=COLOR_ACCENT_CYAN, width=3)
            core_r = base_r * 0.65
            self.create_oval(cx - core_r, cy - core_r, cx + core_r, cy + core_r, fill=COLOR_ACCENT_CYAN, outline=COLOR_ACCENT_BLUE, width=2)

        elif self.state == "PROCESSING":
            # Planetary orbital rings spinning rapidly
            base_r = 42
            self.create_oval(cx - base_r, cy - base_r, cx + base_r, cy + base_r, fill="#123D28", outline=COLOR_ACCENT_PURPLE, width=2)

            for i in range(4):
                angle = math.radians((f * 8 + i * 90) % 360)
                orbit_r = 55 + math.sin(f * 0.1 + i) * 6
                ox = cx + math.cos(angle) * orbit_r
                oy = cy + math.sin(angle) * (orbit_r * 0.45)
                dot_color = COLOR_ACCENT_CYAN if i % 2 == 0 else COLOR_ACCENT_PINK
                self.create_oval(ox - 5, oy - 5, ox + 5, oy + 5, fill=dot_color, outline="")

            # Center core
            self.create_oval(cx - 25, cy - 25, cx + 25, cy + 25, fill=COLOR_ACCENT_PURPLE, outline=COLOR_ACCENT_PINK, width=2)

        elif self.state == "SPEAKING":
            # Audio-reactive Equalizer waves pulsating
            base_r = 42 + math.sin(f * 0.25) * 6
            self.create_oval(cx - base_r, cy - base_r, cx + base_r, cy + base_r, fill="#123D28", outline=COLOR_ACCENT_PINK, width=2)
            self.create_oval(cx - base_r*0.6, cy - base_r*0.6, cx + base_r*0.6, cy + base_r*0.6, fill=COLOR_ACCENT_PURPLE, outline="")

            # Vertical sound wave bars
            num_bars = 9
            bar_spacing = 14
            start_x = cx - ((num_bars - 1) * bar_spacing) // 2

            for i in range(num_bars):
                bx = start_x + i * bar_spacing
                height_factor = math.sin(f * 0.35 + i * 0.8) * 0.5 + 0.5
                bar_h = 10 + height_factor * 35
                b_color = COLOR_ACCENT_CYAN if i % 2 == 0 else COLOR_ACCENT_PINK
                self.create_line(bx, cy - bar_h, bx, cy + bar_h, fill=b_color, width=3, capstyle=tk.ROUND)

        else:
            # IDLE / STANDBY: Smooth breathing orb with soft concentric glows
            breath = math.sin(f * 0.05)
            r3 = 58 + breath * 4
            self.create_oval(cx - r3, cy - r3, cx + r3, cy + r3, outline="#1D4932", width=2)

            r2 = 46 + breath * 3
            self.create_oval(cx - r2, cy - r2, cx + r2, cy + r2, fill="#123D28", outline=COLOR_ACCENT_BLUE, width=2)

            r1 = 34 + breath * 2
            self.create_oval(cx - r1, cy - r1, cx + r1, cy + r1, fill=COLOR_ACCENT_PURPLE, outline=COLOR_ACCENT_CYAN, width=2)

            r0 = 20 + breath * 1
            self.create_oval(cx - r0, cy - r0, cx + r0, cy + r0, fill=COLOR_ACCENT_CYAN, outline="")

        self.after(35, self._animate)

    def stop(self):
        self.running = False


class MitraSiriUI:
    """
    Siri-style Desktop Interface for Mitra AI.
    Features dark glassmorphism, animated Siri glowing visualizer, subtitle transcript,
    one-click computer automation shortcuts, and voice/text interaction.
    """
    def __init__(self, command_handler_fn=None):
        self.command_handler = command_handler_fn
        self.root = tk.Tk()
        self.root.title("Mitra AI — Computer Automation Assistant")
        self.root.geometry("520x740")
        self.root.minsize(460, 650)
        self.root.configure(bg=COLOR_BG)

        # Style configurations
        self._setup_styles()
        self._build_layout()
        self._refresh_api_button()

        # State binding
        self.is_listening = True

    def _setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background=COLOR_BG)
        style.configure("Card.TFrame", background=COLOR_CARD)

    def _build_layout(self):
        """Build the Aurora Premium Workspace while keeping all assistant hooks intact."""
        self.root.title("MITRA AI — Aurora Workspace")
        self.root.geometry("1440x900")
        self.root.minsize(1100, 720)

        # Shared widget helpers keep the visual language consistent.
        def label(parent, text, size=10, color=COLOR_TEXT_MAIN, weight="normal", **kwargs):
            return tk.Label(
                parent, text=text, font=("Segoe UI", size, weight),
                fg=color, bg=kwargs.pop("bg", COLOR_CARD), **kwargs
            )

        def action_button(parent, text, command, primary=False, **kwargs):
            bg = COLOR_ACCENT_CYAN if primary else "#16452B"
            fg = "#07111D" if primary else COLOR_TEXT_MAIN
            return tk.Button(
                parent, text=text, command=command,
                font=("Segoe UI", 9, "bold"), fg=fg, bg=bg,
                activebackground=COLOR_ACCENT_BLUE if primary else "#1D5A38",
                activeforeground="#07111D" if primary else COLOR_ACCENT_CYAN,
                relief=tk.FLAT, bd=0, padx=13, pady=9,
                cursor="hand2", **kwargs
            )

        # Top bar
        header = tk.Frame(self.root, bg=COLOR_BG, height=78)
        header.pack(fill=tk.X, padx=26, pady=(18, 14))
        header.pack_propagate(False)

        brand = tk.Frame(header, bg=COLOR_BG)
        brand.pack(side=tk.LEFT, fill=tk.Y)
        mark = tk.Frame(brand, bg="#123D28", width=44, height=44,
                        highlightthickness=1, highlightbackground="#2E6B48")
        mark.pack(side=tk.LEFT, pady=8)
        mark.pack_propagate(False)
        label(mark, "M", 22, COLOR_ACCENT_CYAN, "bold", bg="#123D28").place(relx=0.5, rely=0.5, anchor="center")
        brand_text = tk.Frame(brand, bg=COLOR_BG)
        brand_text.pack(side=tk.LEFT, padx=(12, 0), pady=9)
        label(brand_text, "MITRA", 18, COLOR_TEXT_MAIN, "bold", bg=COLOR_BG).pack(anchor="w")
        label(brand_text, "PERSONAL INTELLIGENCE WORKSPACE", 8, COLOR_TEXT_MUTED, "bold", bg=COLOR_BG).pack(anchor="w", pady=(1, 0))

        actions = tk.Frame(header, bg=COLOR_BG)
        actions.pack(side=tk.RIGHT, fill=tk.Y)
        self.status_badge = label(actions, "● STANDBY", 9, COLOR_ACCENT_CYAN, "bold", bg="#102D1D", padx=13, pady=9)
        self.status_badge.pack(side=tk.LEFT, padx=(0, 9), pady=12)

        self.live_btn = action_button(actions, "◉  START LIVE", self._on_toggle_live)
        self.live_btn.pack(side=tk.LEFT, padx=4, pady=10)
        self.key_btn = action_button(actions, "GEMINI", self._open_api_key_dialog)
        self.key_btn.pack(side=tk.LEFT, padx=4, pady=10)
        self.import_btn = action_button(actions, "IMPORT", self._open_import_dialog)
        self.import_btn.pack(side=tk.LEFT, padx=4, pady=10)
        self.history_btn = action_button(actions, "MEMORY", self._open_history_dialog)
        self.history_btn.pack(side=tk.LEFT, padx=4, pady=10)
        self.lang_btn = action_button(actions, "AUTO  ▾", self._toggle_language)
        self.lang_btn.pack(side=tk.LEFT, padx=4, pady=10)

        # Three-column workspace: navigation, conversation, and action rail.
        body = tk.Frame(self.root, bg=COLOR_BG)
        body.pack(fill=tk.BOTH, expand=True, padx=26, pady=(0, 24))

        sidebar = tk.Frame(body, bg=COLOR_CARD, width=212,
                           highlightthickness=1, highlightbackground=COLOR_CARD_BORDER)
        sidebar.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 16))
        sidebar.pack_propagate(False)
        label(sidebar, "YOUR WORKSPACE", 8, COLOR_TEXT_MUTED, "bold").pack(anchor="w", padx=18, pady=(23, 14))

        def nav_item(text, active=False, command=None):
            bg = "#1A2B45" if active else COLOR_CARD
            fg = COLOR_ACCENT_CYAN if active else COLOR_TEXT_MUTED
            button = tk.Button(
                sidebar, text=text, anchor="w",
                font=("Segoe UI", 10, "bold" if active else "normal"),
                fg=fg, bg=bg, activebackground="#1D5A38",
                activeforeground=COLOR_ACCENT_CYAN, relief=tk.FLAT, bd=0,
                padx=15, pady=12, cursor="hand2",
                command=command or (lambda: None)
            )
            button.pack(fill=tk.X, padx=10, pady=3)
            return button

        nav_item("◉   Assistant", True)
        nav_item("▤   Conversation memory", command=self._open_history_dialog)
        nav_item("⌘   Automations")
        nav_item("▧   Screen intelligence")
        nav_item("⚙   Preferences", command=self._open_api_key_dialog)

        tk.Frame(sidebar, bg=COLOR_CARD_BORDER, height=1).pack(fill=tk.X, padx=16, pady=19)
        label(sidebar, "QUICK ACCESS", 8, COLOR_TEXT_MUTED, "bold").pack(anchor="w", padx=18, pady=(0, 9))
        nav_item("＋   Import conversations", command=self._open_import_dialog)
        nav_item("◷   Recent activity", command=self._open_history_dialog)

        identity = tk.Frame(sidebar, bg="#081A11", highlightthickness=1, highlightbackground="#243650")
        identity.pack(side=tk.BOTTOM, fill=tk.X, padx=12, pady=13)
        label(identity, "MITRA CORE", 9, COLOR_ACCENT_CYAN, "bold", bg="#081A11").pack(anchor="w", padx=12, pady=(11, 3))
        label(identity, "Local workspace  •  Private by design", 8, COLOR_TEXT_MUTED,
              bg="#081A11", wraplength=165, justify=tk.LEFT).pack(anchor="w", padx=12, pady=(0, 11))

        center = tk.Frame(body, bg=COLOR_BG)
        center.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        welcome = tk.Frame(center, bg=COLOR_BG)
        welcome.pack(fill=tk.X, pady=(2, 15))
        label(welcome, "Your ideas, meet your AI.", 23, COLOR_TEXT_MAIN, "bold", bg=COLOR_BG).pack(anchor="w")
        label(welcome, "A calmer, smarter space to ask, create, and get things done.",
              10, COLOR_TEXT_MUTED, bg=COLOR_BG).pack(anchor="w", pady=(5, 0))

        hero = tk.Frame(center, bg="#102D1D", highlightthickness=1, highlightbackground="#304866")
        hero.pack(fill=tk.X, pady=(0, 15))
        hero_copy = tk.Frame(hero, bg="#102D1D")
        hero_copy.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=22, pady=19)
        label(hero_copy, "MITRA INTELLIGENCE", 8, COLOR_ACCENT_CYAN, "bold", bg="#102D1D").pack(anchor="w")
        label(hero_copy, "Ready to think with you.", 17, COLOR_TEXT_MAIN, "bold", bg="#102D1D").pack(anchor="w", pady=(7, 3))
        label(hero_copy, "Type a question, use your voice, or choose a focused action.",
              9, "#B2C1D8", bg="#102D1D").pack(anchor="w")
        self.orb = SiriOrbCanvas(hero, width=176, height=132, bg="#102D1D")
        self.orb.pack(side=tk.RIGHT, padx=24, pady=5)
        self.orb.bind("<Button-1>", lambda e: self._on_interrupt())
        self.root.bind("<Escape>", lambda e: self._on_interrupt())

        # Conversation desk
        self.dialogue_card = tk.Frame(center, bg=COLOR_CARD, highlightthickness=1,
                                      highlightbackground=COLOR_CARD_BORDER)
        self.dialogue_card.pack(fill=tk.BOTH, expand=True, pady=(0, 13))
        conversation_head = tk.Frame(self.dialogue_card, bg=COLOR_CARD)
        conversation_head.pack(fill=tk.X, padx=21, pady=(17, 12))
        label(conversation_head, "CONVERSATION", 8, COLOR_TEXT_MUTED, "bold").pack(side=tk.LEFT)
        label(conversation_head, "●  ENCRYPTED LOCAL SESSION", 8, COLOR_ACCENT_CYAN, "bold").pack(side=tk.RIGHT)
        tk.Frame(self.dialogue_card, bg=COLOR_CARD_BORDER, height=1).pack(fill=tk.X, padx=20)

        transcript = tk.Frame(self.dialogue_card, bg=COLOR_CARD)
        transcript.pack(fill=tk.BOTH, expand=True, padx=22, pady=17)
        label(transcript, "YOU", 8, COLOR_ACCENT_BLUE, "bold").pack(anchor="w")
        self.user_label = label(
            transcript, "Start with a question — for example, “What can you help me with?”",
            10, COLOR_TEXT_MAIN, bg="#16452B", wraplength=650, justify=tk.LEFT,
            anchor="w", padx=16, pady=12
        )
        self.user_label.pack(anchor="e", pady=(5, 18), padx=(100, 0))
        label(transcript, "MITRA", 8, COLOR_ACCENT_CYAN, "bold").pack(anchor="w")
        self.mitra_label = label(
            transcript, "Hello! I’m Mitra. Your assistant is online and ready to help.",
            11, COLOR_TEXT_MAIN, bg="#102D1D", wraplength=680, justify=tk.LEFT,
            anchor="w", padx=16, pady=12
        )
        self.mitra_label.pack(anchor="w", pady=(5, 4), padx=(0, 100))

        self.vision_frame = tk.Frame(self.dialogue_card, bg="#081A11",
                                     highlightthickness=1, highlightbackground="#24583A")
        v_head = tk.Frame(self.vision_frame, bg="#081A11")
        v_head.pack(fill=tk.X, padx=14, pady=(10, 6))
        self.v_title_lbl = label(v_head, "SCREEN INTELLIGENCE", 8, COLOR_ACCENT_CYAN, "bold", bg="#081A11")
        self.v_title_lbl.pack(side=tk.LEFT)
        self.v_copy_btn = action_button(self.vision_frame, "COPY DETAILS", self._copy_vision_details)
        self.v_copy_btn.pack(side=tk.RIGHT, padx=12, pady=(0, 9))
        v_box = tk.Frame(self.vision_frame, bg="#081A11")
        v_box.pack(fill=tk.BOTH, expand=True, padx=12, pady=(0, 10))
        self.v_scroll = tk.Scrollbar(v_box)
        self.v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.v_text = tk.Text(
            v_box, font=("Consolas", 9), bg="#081A11", fg="#DCE8F7",
            insertbackground=COLOR_ACCENT_CYAN, wrap=tk.WORD,
            yscrollcommand=self.v_scroll.set, relief=tk.FLAT, height=4, padx=10, pady=8
        )
        self.v_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.v_scroll.config(command=self.v_text.yview)

        # Composer
        composer = tk.Frame(center, bg=COLOR_CARD, highlightthickness=1,
                            highlightbackground=COLOR_CARD_BORDER)
        composer.pack(fill=tk.X, pady=(0, 10))
        label(composer, "MESSAGE MITRA", 8, COLOR_TEXT_MUTED, "bold").pack(anchor="w", padx=17, pady=(11, 0))
        composer_row = tk.Frame(composer, bg=COLOR_CARD)
        composer_row.pack(fill=tk.X, padx=9, pady=(2, 9))
        self.input_entry = tk.Entry(
            composer_row, font=("Segoe UI", 11), bg="#071A10", fg=COLOR_TEXT_MAIN,
            insertbackground=COLOR_ACCENT_CYAN, relief=tk.FLAT, bd=0
        )
        self.input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(8, 10), pady=9, ipady=8)
        self.input_entry.bind("<Return>", lambda e: self._on_send_click())
        send_btn = action_button(composer_row, "SEND  ➤", self._on_send_click, primary=True)
        send_btn.pack(side=tk.RIGHT, padx=5, pady=5)

        # Right rail
        rail = tk.Frame(body, bg=COLOR_CARD, width=246,
                        highlightthickness=1, highlightbackground=COLOR_CARD_BORDER)
        rail.pack(side=tk.RIGHT, fill=tk.Y, padx=(16, 0))
        rail.pack_propagate(False)
        label(rail, "TOOLS & SHORTCUTS", 8, COLOR_TEXT_MUTED, "bold").pack(anchor="w", padx=17, pady=(22, 13))
        label(rail, "Make a move.", 14, COLOR_TEXT_MAIN, "bold").pack(anchor="w", padx=17, pady=(0, 4))
        label(rail, "Choose an action to get started.", 8, COLOR_TEXT_MUTED).pack(anchor="w", padx=17, pady=(0, 12))

        shortcuts = [
            ("⌕   Analyze screen", "analyze what is on my screen"),
            ("⌁   Debug an error", "analyze this error on my screen"),
            ("▣   Take screenshot", "take a screenshot"),
            ("◉   System status", "system status"),
            ("ϟ   Battery status", "battery status"),
            ("◷   Current time", "what is the time"),
            ("⌘   Open YouTube", "open youtube"),
            ("▤   Open Notepad", "open notepad"),
            ("☼   Brightness 50%", "set brightness to 50%"),
            ("◖   Volume 50%", "set volume to 50%"),
            ("ಕ   ಕನ್ನಡ mode", "switch to kannada"),
        ]
        for text, command in shortcuts:
            button = tk.Button(
                rail, text=text, anchor="w", font=("Segoe UI", 9),
                fg=COLOR_TEXT_MAIN, bg="#123D28", activebackground="#1D5A38",
                activeforeground=COLOR_ACCENT_CYAN, relief=tk.FLAT, bd=0,
                padx=12, pady=10, cursor="hand2",
                command=lambda query=command: self._trigger_command(query)
            )
            button.pack(fill=tk.X, padx=12, pady=3)

        tk.Frame(rail, bg=COLOR_CARD_BORDER, height=1).pack(fill=tk.X, padx=15, pady=15)
        label(rail, "QUICK TIP", 8, COLOR_ACCENT_CYAN, "bold").pack(anchor="w", padx=17)
        label(rail, "Press ESC or select the orb to interrupt Mitra’s speech.",
              8, COLOR_TEXT_MUTED, wraplength=205, justify=tk.LEFT).pack(anchor="w", padx=17, pady=(6, 14))

    def set_live_session_controller(self, controller_fn):
        """Registers a callable from main.py to toggle the live audio session."""
        self._live_session_controller = controller_fn

    def _on_toggle_live(self):
        """Toggles real-time bidirectional live streaming mode."""
        if hasattr(self, "_live_session_controller") and self._live_session_controller:
            try:
                is_active = self._live_session_controller()
                if is_active:
                    self.live_btn.config(text="🔴 LIVE ON", fg=COLOR_ACCENT_PINK)
                    self.status_badge.config(text="● LIVE SESSION", fg=COLOR_ACCENT_PINK)
                else:
                    self.live_btn.config(text="🎙️ LIVE", fg=COLOR_TEXT_MAIN)
                    self.status_badge.config(text="● STANDBY", fg=COLOR_ACCENT_CYAN)
            except Exception as e:
                print(f"[UI Live Toggle Error]: {e}")

    def _on_interrupt(self):
        """Triggered by Escape key or orb click to cut off assistant speech immediately."""
        try:
            from engine import interrupt_speech
            interrupt_speech()
        except Exception:
            pass
        if hasattr(self, "_live_session_ref") and self._live_session_ref:
            try:
                self._live_session_ref.interrupt()
            except Exception:
                pass

    def set_state(self, state: str):
        """Thread-safe state update for Siri Orb and status pill."""
        self.root.after(0, self._apply_state, state)

    def _apply_state(self, state: str):
        self.orb.set_state(state)
        badges = {
            "IDLE": ("● STANDBY", COLOR_ACCENT_CYAN),
            "LISTENING": ("● LISTENING...", COLOR_ACCENT_PINK),
            "PROCESSING": ("● THINKING...", COLOR_ACCENT_PURPLE),
            "SPEAKING": ("● SPEAKING...", COLOR_ACCENT_BLUE),
        }
        text, color = badges.get(state, ("● ACTIVE", COLOR_ACCENT_CYAN))
        self.status_badge.config(text=text, fg=color)

    def set_user_speech(self, text: str):
        """Thread-safe update of user speech bubble."""
        self.root.after(0, lambda: self.user_label.config(text=f'You: "{text}"', fg=COLOR_TEXT_MAIN))

    def set_mitra_response(self, text: str):
        """Thread-safe update of Mitra's vocal response bubble."""
        def _update():
            self.mitra_label.config(text=f"Mitra: {text}", fg=COLOR_TEXT_MAIN)
        self.root.after(0, _update)


    def set_visual_analysis(self, title: str, spoken_summary: str, details_text: str):
        """
        Thread-safe update to display multimodal screen analysis inside the Tkinter card.
        Shows the spoken summary in the main label and extracted code / debugging advice in the vision card.
        """
        def _update():
            self.mitra_label.config(text=f"Mitra: {spoken_summary}", fg=COLOR_TEXT_MAIN)
            self._last_vision_details = details_text
            self.v_title_lbl.config(text=f"🔍 {title.upper()[:35]}")
            self.v_text.config(state=tk.NORMAL)
            self.v_text.delete("1.0", tk.END)
            self.v_text.insert(tk.END, details_text)
            self.v_text.config(state=tk.DISABLED)
            if not self.vision_frame.winfo_ismapped():
                self.vision_frame.pack(fill=tk.BOTH, expand=True, padx=12, pady=(0, 10))
        self.root.after(0, _update)

    def _copy_vision_details(self):
        """Copies the extracted code or debugging advice to the Windows clipboard."""
        if hasattr(self, "_last_vision_details") and self._last_vision_details:
            try:
                import pyperclip
                pyperclip.copy(self._last_vision_details)
                self.v_copy_btn.config(text="✅ COPIED!")
                self.root.after(1500, lambda: self.v_copy_btn.config(text="📋 COPY ADVICE"))
            except Exception:
                pass

    def _on_send_click(self):
        query = self.input_entry.get().strip()
        if query:
            self.input_entry.delete(0, tk.END)
            self._trigger_command(query)

    def _trigger_command(self, query: str):
        self.set_user_speech(query)
        if self.command_handler:
            threading.Thread(target=self.command_handler, args=(query,), daemon=True).start()

    def _refresh_api_button(self):
        """Updates the header API button text and style according to Gemini status."""
        try:
            from brain import get_api_status
            status = get_api_status()
            if status["configured"]:
                self.key_btn.config(
                    text="⚡ GEMINI",
                    fg=COLOR_ACCENT_CYAN,
                    bg=COLOR_CARD
                )
            else:
                self.key_btn.config(
                    text="🔑 API KEY",
                    fg=COLOR_TEXT_MAIN,
                    bg=COLOR_CARD
                )
        except Exception:
            pass

    def _open_api_key_dialog(self):
        """Opens a modern dark dialog to configure and test the Gemini API Key."""
        import webbrowser
        from brain import get_api_status, save_api_key

        dialog = tk.Toplevel(self.root)
        dialog.title("Mitra AI — Gemini API Settings")
        dialog.geometry("450x390")
        dialog.resizable(False, False)
        dialog.configure(bg=COLOR_BG)
        dialog.transient(self.root)
        dialog.grab_set()

        # Center dialog relative to main window
        try:
            x = self.root.winfo_x() + (self.root.winfo_width() // 2) - 225
            y = self.root.winfo_y() + (self.root.winfo_height() // 2) - 195
            dialog.geometry(f"+{x}+{y}")
        except Exception:
            pass

        # Container card
        card = tk.Frame(dialog, bg=COLOR_CARD, highlightthickness=1, highlightbackground=COLOR_CARD_BORDER)
        card.pack(fill=tk.BOTH, expand=True, padx=16, pady=16)

        # Title
        tk.Label(
            card,
            text="⚡ Google Gemini API Configuration",
            font=("Segoe UI", 12, "bold"),
            fg=COLOR_TEXT_MAIN,
            bg=COLOR_CARD
        ).pack(anchor="w", padx=15, pady=(15, 4))

        tk.Label(
            card,
            text="Add your Gemini API key to enable direct voice reasoning and question answering.",
            font=("Segoe UI", 9),
            fg=COLOR_TEXT_MUTED,
            bg=COLOR_CARD,
            wraplength=380,
            justify=tk.LEFT
        ).pack(anchor="w", padx=15, pady=(0, 10))

        # Status row
        status = get_api_status()
        status_text = f"Status: Connected ({status['masked_key']})" if status["configured"] else "Status: Not configured (Web search fallback active)"
        status_color = COLOR_ACCENT_CYAN if status["configured"] else COLOR_ACCENT_PINK
        status_lbl = tk.Label(card, text=status_text, font=("Segoe UI", 9, "bold"), fg=status_color, bg=COLOR_CARD)
        status_lbl.pack(anchor="w", padx=15, pady=(0, 10))

        # Link button to Google AI Studio
        link_btn = tk.Button(
            card,
            text="🌐 Get a free API key at Google AI Studio ↗",
            font=("Segoe UI", 9, "underline"),
            fg=COLOR_ACCENT_BLUE,
            bg=COLOR_CARD,
            activebackground=COLOR_CARD,
            activeforeground=COLOR_ACCENT_CYAN,
            relief=tk.FLAT,
            bd=0,
            cursor="hand2",
            command=lambda: webbrowser.open("https://aistudio.google.com/app/apikey")
        )
        link_btn.pack(anchor="w", padx=15, pady=(0, 10))

        # Input label
        tk.Label(card, text="Gemini API Key:", font=("Segoe UI", 9, "bold"), fg=COLOR_TEXT_MAIN, bg=COLOR_CARD).pack(anchor="w", padx=15, pady=(0, 4))

        # Entry container
        entry_frame = tk.Frame(card, bg=COLOR_CARD_BORDER, padx=1, pady=1)
        entry_frame.pack(fill=tk.X, padx=15, pady=(0, 6))

        key_entry = tk.Entry(
            entry_frame,
            font=("Consolas", 10),
            bg=COLOR_BG,
            fg=COLOR_TEXT_MAIN,
            insertbackground=COLOR_ACCENT_CYAN,
            relief=tk.FLAT,
            bd=5,
            show="*"
        )
        key_entry.pack(fill=tk.X)

        # Show / Hide toggle
        show_var = tk.BooleanVar(value=False)
        def toggle_show():
            key_entry.config(show="" if show_var.get() else "*")

        cb = tk.Checkbutton(
            card,
            text="Show API Key",
            variable=show_var,
            command=toggle_show,
            font=("Segoe UI", 8),
            fg=COLOR_TEXT_MUTED,
            bg=COLOR_CARD,
            activebackground=COLOR_CARD,
            activeforeground=COLOR_TEXT_MAIN,
            selectcolor=COLOR_BG
        )
        cb.pack(anchor="w", padx=15, pady=(0, 6))

        # Result / Feedback label
        feedback_lbl = tk.Label(card, text="", font=("Segoe UI", 9), fg=COLOR_ACCENT_PINK, bg=COLOR_CARD, wraplength=380)
        feedback_lbl.pack(fill=tk.X, padx=15, pady=(0, 8))

        # Action Buttons frame
        btn_frame = tk.Frame(card, bg=COLOR_CARD)
        btn_frame.pack(fill=tk.X, padx=15, pady=(0, 15))

        def on_save():
            entered_key = key_entry.get().strip()
            if not entered_key:
                feedback_lbl.config(text="Please enter an API key.", fg=COLOR_ACCENT_PINK)
                return

            feedback_lbl.config(text="⏳ Verifying key with Gemini API...", fg=COLOR_ACCENT_CYAN)
            save_btn.config(state=tk.DISABLED)

            def test_and_save_worker():
                success, msg = save_api_key(entered_key)
                def update_ui():
                    save_btn.config(state=tk.NORMAL)
                    if success:
                        feedback_lbl.config(text="✅ " + msg, fg=COLOR_ACCENT_CYAN)
                        status_lbl.config(text=f"Status: Connected ({entered_key[:6]}...{entered_key[-4:]})", fg=COLOR_ACCENT_CYAN)
                        self.set_mitra_response("Gemini API connected successfully! It's a pleasure to assist you. How can I help you today?")
                        self._refresh_api_button()
                        dialog.after(1500, dialog.destroy)
                    else:
                        feedback_lbl.config(text="❌ " + msg, fg=COLOR_ACCENT_PINK)
                dialog.after(0, update_ui)

            threading.Thread(target=test_and_save_worker, daemon=True).start()

        save_btn = tk.Button(
            btn_frame,
            text="SAVE & VERIFY",
            font=("Segoe UI", 9, "bold"),
            fg=COLOR_BG,
            bg=COLOR_ACCENT_CYAN,
            activebackground=COLOR_ACCENT_BLUE,
            relief=tk.FLAT,
            bd=0,
            padx=14,
            pady=6,
            cursor="hand2",
            command=on_save
        )
        save_btn.pack(side=tk.RIGHT, padx=(8, 0))

        cancel_btn = tk.Button(
            btn_frame,
            text="CLOSE",
            font=("Segoe UI", 9),
            fg=COLOR_TEXT_MUTED,
            bg=COLOR_CARD,
            activebackground=COLOR_CARD_BORDER,
            activeforeground=COLOR_TEXT_MAIN,
            relief=tk.FLAT,
            bd=0,
            padx=10,
            pady=6,
            cursor="hand2",
            command=dialog.destroy
        )
        cancel_btn.pack(side=tk.RIGHT)

    def _open_import_dialog(self):
        """Opens a dark-themed dialog allowing users to upload and import Gemini conversation exports."""
        import os
        import webbrowser
        from database import get_total_interactions_count
        from importer import import_gemini_path

        dialog = tk.Toplevel(self.root)
        dialog.title("Import Gemini Conversations — Mitra AI")
        dialog.geometry("490x530")
        dialog.resizable(False, False)
        dialog.configure(bg=COLOR_BG)
        dialog.transient(self.root)
        dialog.grab_set()

        try:
            x = self.root.winfo_x() + (self.root.winfo_width() // 2) - 245
            y = self.root.winfo_y() + (self.root.winfo_height() // 2) - 265
            dialog.geometry(f"+{x}+{y}")
        except Exception:
            pass

        card = tk.Frame(dialog, bg=COLOR_CARD, highlightthickness=1, highlightbackground=COLOR_CARD_BORDER)
        card.pack(fill=tk.BOTH, expand=True, padx=16, pady=16)

        # Title
        tk.Label(
            card,
            text="📥 Import Gemini Conversations",
            font=("Segoe UI", 12, "bold"),
            fg=COLOR_TEXT_MAIN,
            bg=COLOR_CARD
        ).pack(anchor="w", padx=15, pady=(15, 4))

        tk.Label(
            card,
            text="Collect your previous Gemini / Bard chats from Google Takeout or custom export files and upload them into Mitra AI's memory.",
            font=("Segoe UI", 9),
            fg=COLOR_TEXT_MUTED,
            bg=COLOR_CARD,
            wraplength=420,
            justify=tk.LEFT
        ).pack(anchor="w", padx=15, pady=(0, 8))

        # Memory count indicator
        count = get_total_interactions_count()
        count_lbl = tk.Label(
            card,
            text=f"🧠 Current Stored Interactions: {count}",
            font=("Segoe UI", 9, "bold"),
            fg=COLOR_ACCENT_CYAN,
            bg=COLOR_CARD
        )
        count_lbl.pack(anchor="w", padx=15, pady=(0, 10))

        # Supported formats frame
        fmt_frame = tk.Frame(card, bg=COLOR_BG, padx=10, pady=8, highlightthickness=1, highlightbackground=COLOR_CARD_BORDER)
        fmt_frame.pack(fill=tk.X, padx=15, pady=(0, 12))

        tk.Label(
            fmt_frame,
            text="Supported Export Formats:",
            font=("Segoe UI", 8, "bold"),
            fg=COLOR_ACCENT_BLUE,
            bg=COLOR_BG
        ).pack(anchor="w")

        tk.Label(
            fmt_frame,
            text="• Google Takeout Archive (.zip or folder)\n• JSON chat exports (.json)\n• CSV spreadsheets (.csv)\n• HTML activity logs (.html)\n• Plain text & Markdown transcripts (.txt, .md)",
            font=("Segoe UI", 8),
            fg=COLOR_TEXT_MUTED,
            bg=COLOR_BG,
            justify=tk.LEFT
        ).pack(anchor="w", pady=(2, 0))

        # Link to Google Takeout
        tk.Button(
            card,
            text="🌐 How to export chats from Google Takeout ↗",
            font=("Segoe UI", 8, "underline"),
            fg=COLOR_ACCENT_BLUE,
            bg=COLOR_CARD,
            activebackground=COLOR_CARD,
            activeforeground=COLOR_ACCENT_CYAN,
            relief=tk.FLAT,
            bd=0,
            cursor="hand2",
            command=lambda: webbrowser.open("https://takeout.google.com")
        ).pack(anchor="w", padx=15, pady=(0, 10))

        # File Selection Input Frame
        tk.Label(card, text="Select Export File or Folder:", font=("Segoe UI", 9, "bold"), fg=COLOR_TEXT_MAIN, bg=COLOR_CARD).pack(anchor="w", padx=15, pady=(0, 4))

        sel_frame = tk.Frame(card, bg=COLOR_CARD)
        sel_frame.pack(fill=tk.X, padx=15, pady=(0, 8))

        path_entry = tk.Entry(
            sel_frame,
            font=("Segoe UI", 9),
            bg=COLOR_BG,
            fg=COLOR_TEXT_MAIN,
            insertbackground=COLOR_ACCENT_CYAN,
            relief=tk.FLAT,
            bd=5
        )
        path_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 6))

        def browse_file():
            f = filedialog.askopenfilename(
                title="Select Gemini Export File",
                filetypes=[
                    ("All Supported Exports", "*.json;*.zip;*.csv;*.html;*.htm;*.txt;*.md"),
                    ("Google Takeout ZIP", "*.zip"),
                    ("JSON Chat Export", "*.json"),
                    ("CSV Spreadsheet", "*.csv"),
                    ("HTML Activity Export", "*.html;*.htm"),
                    ("Text / Markdown Transcript", "*.txt;*.md"),
                    ("All Files", "*.*")
                ]
            )
            if f:
                path_entry.delete(0, tk.END)
                path_entry.insert(0, f)

        def browse_folder():
            d = filedialog.askdirectory(title="Select Extracted Takeout Folder")
            if d:
                path_entry.delete(0, tk.END)
                path_entry.insert(0, d)

        file_btn = tk.Button(
            sel_frame,
            text="📂 FILE",
            font=("Segoe UI", 8, "bold"),
            fg=COLOR_TEXT_MAIN,
            bg=COLOR_CARD_BORDER,
            activebackground=COLOR_ACCENT_CYAN,
            activeforeground=COLOR_BG,
            relief=tk.FLAT,
            bd=0,
            padx=8,
            pady=4,
            cursor="hand2",
            command=browse_file
        )
        file_btn.pack(side=tk.LEFT, padx=(0, 4))

        folder_btn = tk.Button(
            sel_frame,
            text="📁 FOLDER",
            font=("Segoe UI", 8, "bold"),
            fg=COLOR_TEXT_MAIN,
            bg=COLOR_CARD_BORDER,
            activebackground=COLOR_ACCENT_CYAN,
            activeforeground=COLOR_BG,
            relief=tk.FLAT,
            bd=0,
            padx=8,
            pady=4,
            cursor="hand2",
            command=browse_folder
        )
        folder_btn.pack(side=tk.LEFT)

        # Status / Feedback label
        feedback_lbl = tk.Label(card, text="", font=("Segoe UI", 9), fg=COLOR_ACCENT_PINK, bg=COLOR_CARD, wraplength=420)
        feedback_lbl.pack(fill=tk.X, padx=15, pady=(4, 10))

        # Bottom Buttons
        btn_frame = tk.Frame(card, bg=COLOR_CARD)
        btn_frame.pack(fill=tk.X, padx=15, pady=(0, 15))

        def start_import():
            target_path = path_entry.get().strip().strip("'\"")
            if not target_path:
                feedback_lbl.config(text="Please select a file or folder to import.", fg=COLOR_ACCENT_PINK)
                return

            if not os.path.exists(target_path):
                feedback_lbl.config(text=f"Selected path does not exist: {target_path}", fg=COLOR_ACCENT_PINK)
                return

            feedback_lbl.config(text="⏳ Parsing and importing conversations...", fg=COLOR_ACCENT_CYAN)
            import_action_btn.config(state=tk.DISABLED)

            def worker():
                res = import_gemini_path(target_path)
                def done():
                    import_action_btn.config(state=tk.NORMAL)
                    if res["success"]:
                        feedback_lbl.config(text="✅ " + res["message"], fg=COLOR_ACCENT_CYAN)
                        new_count = get_total_interactions_count()
                        count_lbl.config(text=f"🧠 Current Stored Interactions: {new_count}")
                        self.set_mitra_response(f"I've imported {res['imported']} previous conversation exchanges into my memory!")
                    else:
                        feedback_lbl.config(text="❌ " + res["message"], fg=COLOR_ACCENT_PINK)
                dialog.after(0, done)

            threading.Thread(target=worker, daemon=True).start()

        import_action_btn = tk.Button(
            btn_frame,
            text="IMPORT NOW",
            font=("Segoe UI", 9, "bold"),
            fg=COLOR_BG,
            bg=COLOR_ACCENT_CYAN,
            activebackground=COLOR_ACCENT_BLUE,
            relief=tk.FLAT,
            bd=0,
            padx=14,
            pady=6,
            cursor="hand2",
            command=start_import
        )
        import_action_btn.pack(side=tk.RIGHT, padx=(8, 0))

        close_btn = tk.Button(
            btn_frame,
            text="CLOSE",
            font=("Segoe UI", 9),
            fg=COLOR_TEXT_MUTED,
            bg=COLOR_CARD,
            activebackground=COLOR_CARD_BORDER,
            activeforeground=COLOR_TEXT_MAIN,
            relief=tk.FLAT,
            bd=0,
            padx=10,
            pady=6,
            cursor="hand2",
            command=dialog.destroy
        )
        close_btn.pack(side=tk.RIGHT)

    def _open_history_dialog(self):
        """Opens a modal to view recent conversations stored in Mitra AI memory."""
        from database import get_recent_interactions, get_total_interactions_count

        dialog = tk.Toplevel(self.root)
        dialog.title("Mitra AI — Conversation Memory")
        dialog.geometry("520x560")
        dialog.minsize(450, 400)
        dialog.configure(bg=COLOR_BG)
        dialog.transient(self.root)

        try:
            x = self.root.winfo_x() + (self.root.winfo_width() // 2) - 260
            y = self.root.winfo_y() + (self.root.winfo_height() // 2) - 280
            dialog.geometry(f"+{x}+{y}")
        except Exception:
            pass

        card = tk.Frame(dialog, bg=COLOR_CARD, highlightthickness=1, highlightbackground=COLOR_CARD_BORDER)
        card.pack(fill=tk.BOTH, expand=True, padx=16, pady=16)

        # Header
        top_bar = tk.Frame(card, bg=COLOR_CARD)
        top_bar.pack(fill=tk.X, padx=15, pady=(15, 8))

        tk.Label(
            top_bar,
            text="📜 Conversation Memory",
            font=("Segoe UI", 12, "bold"),
            fg=COLOR_TEXT_MAIN,
            bg=COLOR_CARD
        ).pack(side=tk.LEFT)

        total_cnt = get_total_interactions_count()
        total_lbl = tk.Label(
            top_bar,
            text=f"Total: {total_cnt}",
            font=("Segoe UI", 9, "bold"),
            fg=COLOR_ACCENT_CYAN,
            bg=COLOR_BG,
            padx=8,
            pady=2
        )
        total_lbl.pack(side=tk.RIGHT)

        # Scrollable text widget for records
        txt_frame = tk.Frame(card, bg=COLOR_BG)
        txt_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 10))

        scrollbar = tk.Scrollbar(txt_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        txt = tk.Text(
            txt_frame,
            bg=COLOR_BG,
            fg=COLOR_TEXT_MAIN,
            font=("Segoe UI", 9),
            wrap=tk.WORD,
            yscrollcommand=scrollbar.set,
            relief=tk.FLAT,
            padx=10,
            pady=10
        )
        txt.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=txt.yview)

        # Configure tags
        txt.tag_configure("time", foreground=COLOR_TEXT_MUTED, font=("Segoe UI", 8, "italic"))
        txt.tag_configure("user", foreground=COLOR_ACCENT_CYAN, font=("Segoe UI", 9, "bold"))
        txt.tag_configure("mitra", foreground=COLOR_TEXT_MAIN, font=("Segoe UI", 9))
        txt.tag_configure("divider", foreground=COLOR_CARD_BORDER)

        def populate_history():
            txt.config(state=tk.NORMAL)
            txt.delete("1.0", tk.END)
            records = get_recent_interactions(limit=60)
            if not records:
                txt.insert(tk.END, "No recorded interactions found in memory yet.\n", "user")
            else:
                for ts, u, r in records:
                    txt.insert(tk.END, f"[{ts}]\n", "time")
                    txt.insert(tk.END, f"You: {u}\n", "user")
                    txt.insert(tk.END, f"Mitra: {r}\n", "mitra")
                    txt.insert(tk.END, "-" * 55 + "\n\n", "divider")
            txt.config(state=tk.DISABLED)

        populate_history()

        # Bottom bar
        bot_bar = tk.Frame(card, bg=COLOR_CARD)
        bot_bar.pack(fill=tk.X, padx=15, pady=(0, 15))

        refresh_btn = tk.Button(
            bot_bar,
            text="🔄 REFRESH",
            font=("Segoe UI", 8, "bold"),
            fg=COLOR_TEXT_MAIN,
            bg=COLOR_CARD_BORDER,
            activebackground=COLOR_ACCENT_CYAN,
            activeforeground=COLOR_BG,
            relief=tk.FLAT,
            bd=0,
            padx=10,
            pady=5,
            cursor="hand2",
            command=populate_history
        )
        refresh_btn.pack(side=tk.LEFT)

        close_btn = tk.Button(
            bot_bar,
            text="CLOSE",
            font=("Segoe UI", 9),
            fg=COLOR_TEXT_MUTED,
            bg=COLOR_CARD,
            activebackground=COLOR_CARD_BORDER,
            activeforeground=COLOR_TEXT_MAIN,
            relief=tk.FLAT,
            bd=0,
            padx=10,
            pady=5,
            cursor="hand2",
            command=dialog.destroy
        )
        close_btn.pack(side=tk.RIGHT)

    def _toggle_language(self):
        """Cycles active speech recognition and conversational language mode."""
        from engine import get_language_mode, set_language_mode
        curr = get_language_mode()
        if curr == "auto":
            set_language_mode("kn")
            self.lang_btn.config(text="🌐 ಕನ್ನಡ", fg=COLOR_ACCENT_PINK)
            self.set_mitra_response("ಕನ್ನಡ ಮೋಡ್ ಸಕ್ರಿಯಗೊಂಡಿದೆ. ನಾನು ನಿಮಗೆ ಹೇಗೆ ಸಹಾಯ ಮಾಡಲಿ?")
        elif curr == "kn":
            set_language_mode("en")
            self.lang_btn.config(text="🌐 EN", fg=COLOR_ACCENT_BLUE)
            self.set_mitra_response("English language mode activated. How may I assist you?")
        else:
            set_language_mode("auto")
            self.lang_btn.config(text="🌐 AUTO", fg=COLOR_ACCENT_CYAN)
            self.set_mitra_response("Bilingual auto mode activated (English + ಕನ್ನಡ).")

    def run(self):

        self.root.mainloop()

    def close(self):
        self.orb.stop()
        try:
            self.root.destroy()
        except Exception:
            pass

