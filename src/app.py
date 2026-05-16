"""
Voice & NLP Studio — Main Application Window (customtkinter)
Offline Version using NLTK
"""

from __future__ import annotations

import tkinter as tk

import customtkinter as ctk

from src.stt import SpeechToText
from src.tts import TextToSpeech
from src.nlp import NLPAnalyzer


# ── Theme ──────────────────────────────────────────────────────────────
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

BG = "#0c0e14"
SURFACE = "#13151f"
SURFACE2 = "#1a1d2e"

TEAL = "#00e5c3"
PURPLE = "#9b7cff"
RED = "#ff5757"

MUTED = "#6b7280"
TEXT = "#e8eaf0"
BORDER = "#2a2d3e"


# ── Helpers ────────────────────────────────────────────────────────────
def mono_label(parent, text, color=MUTED, size=9, **kwargs):
    return ctk.CTkLabel(
        parent,
        text=text,
        font=("Courier New", size),
        text_color=color,
        **kwargs,
    )


def section_label(parent, text):
    return mono_label(
        parent,
        text.upper(),
        color=MUTED,
        size=8,
    )


# ── Main App ───────────────────────────────────────────────────────────
class VoiceNLPApp:
    def __init__(self):
        self.root = ctk.CTk()

        self.root.title("Voice & NLP Studio")
        self.root.geometry("960x780")
        self.root.minsize(800, 650)
        self.root.configure(fg_color=BG)

        self.root.protocol(
            "WM_DELETE_WINDOW",
            self._on_close,
        )

        # Services
        self.stt = SpeechToText()
        self.tts = TextToSpeech()
        self.nlp = NLPAnalyzer()

        # State
        self.is_recording = False

        self._build_ui()
        self._wire_stt()

        self._load_microphones()
        self._load_voices()

    # ──────────────────────────────────────────────────────────────────
    # UI Construction
    # ──────────────────────────────────────────────────────────────────

    def _build_ui(self):
        self._build_header()
        self._build_tabs()

    def _build_header(self):
        header = ctk.CTkFrame(
            self.root,
            fg_color=SURFACE,
            corner_radius=0,
            height=56,
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        ctk.CTkLabel(
            header,
            text="VOICE & NLP STUDIO",
            font=("Courier New", 14, "bold"),
            text_color=TEXT,
        ).pack(side="left", padx=20, pady=16)

    def _build_tabs(self):
        tab_bar = ctk.CTkFrame(
            self.root,
            fg_color=SURFACE,
            corner_radius=0,
            height=44,
        )

        tab_bar.pack(fill="x")
        tab_bar.pack_propagate(False)

        self.tab_buttons = []
        self.tab_frames = []

        labels = [
            "[ SPEECH → TEXT ]",
            "[ TEXT → SPEECH ]",
            "[ NLP ANALYSIS ]",
        ]

        builders = [
            self._build_stt_panel,
            self._build_tts_panel,
            self._build_nlp_panel,
        ]

        content = ctk.CTkFrame(
            self.root,
            fg_color=BG,
            corner_radius=0,
        )

        content.pack(fill="both", expand=True)

        for i, (label, builder) in enumerate(
            zip(labels, builders)
        ):
            btn = ctk.CTkButton(
                tab_bar,
                text=label,
                font=("Courier New", 9),
                width=180,
                height=44,
                fg_color="transparent",
                text_color=MUTED,
                hover_color=SURFACE2,
                corner_radius=0,
                command=lambda idx=i: self._switch_tab(idx),
            )

            btn.pack(side="left")

            self.tab_buttons.append(btn)

            frame = ctk.CTkFrame(
                content,
                fg_color=BG,
                corner_radius=0,
            )

            builder(frame)

            frame.pack(fill="both", expand=True)
            frame.pack_forget()

            self.tab_frames.append(frame)

        self._switch_tab(0)

    def _switch_tab(self, idx):
        for i, frame in enumerate(self.tab_frames):
            if i == idx:
                frame.pack(fill="both", expand=True)

                self.tab_buttons[i].configure(
                    text_color=TEAL
                )

            else:
                frame.pack_forget()

                self.tab_buttons[i].configure(
                    text_color=MUTED
                )

    # ──────────────────────────────────────────────────────────────────
    # STT Panel
    # ──────────────────────────────────────────────────────────────────

    def _build_stt_panel(self, parent):
        scroll = ctk.CTkScrollableFrame(
            parent,
            fg_color=BG,
        )

        scroll.pack(
            fill="both",
            expand=True,
            padx=24,
            pady=16,
        )

        card = self._card(
            scroll,
            "Microphone Input",
        )

        self.mic_btn = ctk.CTkButton(
            card,
            text="🎙",
            font=("Segoe UI Emoji", 28),
            width=80,
            height=80,
            corner_radius=40,
            fg_color=SURFACE2,
            border_color=TEAL,
            border_width=2,
            text_color=TEAL,
            command=self._toggle_recording,
        )

        self.mic_btn.pack(pady=10)

        self.mic_status = mono_label(
            card,
            "Click microphone to start recording",
        )

        self.mic_status.pack()

        section_label(
            card,
            "Microphone",
        ).pack(pady=(12, 4))

        self.mic_var = tk.StringVar(
            value="Default"
        )

        self.mic_menu = ctk.CTkOptionMenu(
            card,
            variable=self.mic_var,
            values=["Default"],
            font=("Courier New", 9),
            fg_color=SURFACE2,
            button_color=SURFACE2,
            button_hover_color=BORDER,
            text_color=TEXT,
            width=300,
        )

        self.mic_menu.pack()

        section_label(
            card,
            "Recognition Language",
        ).pack(pady=(12, 4))

        self.stt_lang_var = tk.StringVar(
            value="en-US"
        )

        self.stt_lang_menu = ctk.CTkOptionMenu(
            card,
            variable=self.stt_lang_var,
            values=[
                "en-US",
                "hi-IN",
                "fr-FR",
                "de-DE",
                "es-ES",
                "zh-CN",
            ],
            font=("Courier New", 9),
            fg_color=SURFACE2,
            button_color=SURFACE2,
            button_hover_color=BORDER,
            text_color=TEXT,
            width=180,
        )

        self.stt_lang_menu.pack()

        out_card = self._card(
            scroll,
            "Transcription Output",
        )

        self.stt_output = ctk.CTkTextbox(
            out_card,
            height=220,
            font=("Courier New", 11),
            fg_color=SURFACE2,
            text_color=TEXT,
        )

        self.stt_output.pack(fill="x")

    # ──────────────────────────────────────────────────────────────────
    # TTS Panel
    # ──────────────────────────────────────────────────────────────────

    def _build_tts_panel(self, parent):
        scroll = ctk.CTkScrollableFrame(
            parent,
            fg_color=BG,
        )

        scroll.pack(
            fill="both",
            expand=True,
            padx=24,
            pady=16,
        )

        card = self._card(
            scroll,
            "Text To Speech",
        )

        self.tts_input = ctk.CTkTextbox(
            card,
            height=220,
            font=("Courier New", 11),
            fg_color=SURFACE2,
            text_color=TEXT,
        )

        self.tts_input.pack(fill="x")

        btn_row = ctk.CTkFrame(
            card,
            fg_color="transparent",
        )

        btn_row.pack(fill="x", pady=10)

        self._btn(
            btn_row,
            "▶ Speak",
            self._start_tts,
            TEAL,
        )

        self._btn(
            btn_row,
            "⏹ Stop",
            self._stop_tts,
            RED,
        )

    # ──────────────────────────────────────────────────────────────────
    # NLP Panel
    # ──────────────────────────────────────────────────────────────────

    def _build_nlp_panel(self, parent):
        scroll = ctk.CTkScrollableFrame(
            parent,
            fg_color=BG,
        )

        scroll.pack(
            fill="both",
            expand=True,
            padx=24,
            pady=16,
        )

        card = self._card(
            scroll,
            "NLP Analysis",
        )

        self.nlp_input = ctk.CTkTextbox(
            card,
            height=180,
            font=("Courier New", 11),
            fg_color=SURFACE2,
            text_color=TEXT,
        )

        self.nlp_input.pack(fill="x")

        btn_row = ctk.CTkFrame(
            card,
            fg_color="transparent",
        )

        btn_row.pack(fill="x", pady=10)

        self._btn(
            btn_row,
            "Analyze",
            self._run_nlp,
            PURPLE,
        )

        self.nlp_status = mono_label(
            card,
            "",
        )

        self.nlp_status.pack(
            anchor="w",
            pady=10,
        )

        self.nlp_result_box = ctk.CTkTextbox(
            card,
            height=240,
            font=("Courier New", 10),
            fg_color=SURFACE2,
            text_color=TEXT,
        )

        self.nlp_result_box.pack(fill="x")

    # ──────────────────────────────────────────────────────────────────
    # Helpers
    # ──────────────────────────────────────────────────────────────────

    def _card(self, parent, title):
        outer = ctk.CTkFrame(
            parent,
            fg_color=SURFACE,
            corner_radius=12,
            border_color=BORDER,
            border_width=1,
        )

        outer.pack(
            fill="x",
            pady=(0, 12),
        )

        section_label(
            outer,
            title,
        ).pack(
            anchor="w",
            padx=16,
            pady=(12, 8),
        )

        inner = ctk.CTkFrame(
            outer,
            fg_color="transparent",
        )

        inner.pack(
            fill="x",
            padx=16,
            pady=(0, 14),
        )

        return inner

    def _btn(
        self,
        parent,
        text,
        command,
        color,
    ):
        btn = ctk.CTkButton(
            parent,
            text=text,
            font=("Courier New", 9),
            height=30,
            fg_color="transparent",
            border_color=color,
            border_width=1,
            text_color=color,
            hover_color=SURFACE2,
            command=command,
        )

        btn.pack(
            side="left",
            padx=(0, 8),
        )

        return btn

    # ──────────────────────────────────────────────────────────────────
    # STT Logic
    # ──────────────────────────────────────────────────────────────────

    def _wire_stt(self):
        self.stt.on_result = self._on_stt_result
        self.stt.on_error = self._on_stt_error

    def _load_microphones(self):
        try:
            mics = self.stt.get_microphones()

            values = ["Default"] + mics

            self.mic_menu.configure(
                values=values
            )

        except Exception as e:
            print(e)

    def _load_voices(self):
        self._voices = self.tts.get_voices()

    def _toggle_recording(self):
        if self.is_recording:
            self._stop_recording()
        else:
            self._start_recording()

    def _start_recording(self):
        self.is_recording = True

        self.stt_output.delete("1.0", "end")

        selected = self.mic_var.get()

        device_index = None

        if selected != "Default":
            mics = self.stt.get_microphones()

            if selected in mics:
                device_index = mics.index(selected)

        language = self.stt_lang_var.get()

        self.stt.start(
            device_index=device_index,
            language=language,
        )

        self.mic_status.configure(
            text="Recording...",
            text_color=RED,
        )

    def _stop_recording(self):
        self.is_recording = False

        self.stt.stop()

        self.mic_status.configure(
            text="Stopped",
            text_color=MUTED,
        )

    def _on_stt_result(self, text, is_final):
        self.stt_output.insert(
            "end",
            f"{text}\n",
        )

        self.stt_output.see("end")

    def _on_stt_error(self, error):
        self.mic_status.configure(
            text=f"Error: {error}",
            text_color=RED,
        )

    # ──────────────────────────────────────────────────────────────────
    # TTS Logic
    # ──────────────────────────────────────────────────────────────────

    def _start_tts(self):
        text = self.tts_input.get(
            "1.0",
            "end",
        ).strip()

        if not text:
            return

        self.tts.speak(text)

    def _stop_tts(self):
        self.tts.stop()

    # ──────────────────────────────────────────────────────────────────
    # NLP Logic
    # ──────────────────────────────────────────────────────────────────

    def _run_nlp(self):
        text = self.nlp_input.get(
            "1.0",
            "end",
        ).strip()

        if not text:
            return

        self.nlp.on_start = lambda: self.root.after(
            0,
            self.nlp_status.configure,
            {
                "text": "Analyzing...",
                "text_color": PURPLE,
            },
        )

        self.nlp.on_result = lambda result: self.root.after(
            0,
            self._display_nlp_result,
            result,
        )

        self.nlp.on_error = lambda e: self.root.after(
            0,
            self.nlp_status.configure,
            {
                "text": f"Error: {e}",
                "text_color": RED,
            },
        )

        self.nlp.analyze(text)

    def _display_nlp_result(self, result):
        self.nlp_status.configure(
            text="Analysis Complete",
            text_color=TEAL,
        )

        output = (
            f"Sentiment: {result.sentiment}\n\n"
            f"Scores:\n"
            f"  Positive: {result.sentiment_scores['positive']:.2f}\n"
            f"  Negative: {result.sentiment_scores['negative']:.2f}\n"
            f"  Neutral : {result.sentiment_scores['neutral']:.2f}\n\n"
            f"Summary:\n{result.summary}\n\n"
            f"Keywords:\n"
        )

        for kw in result.keywords:
            output += f"• {kw}\n"

        self.nlp_result_box.delete(
            "1.0",
            "end",
        )

        self.nlp_result_box.insert(
            "1.0",
            output,
        )

    # ──────────────────────────────────────────────────────────────────
    # Cleanup
    # ──────────────────────────────────────────────────────────────────

    def _on_close(self):
        self.stt.stop()
        self.tts.stop()

        self.root.destroy()

    # ──────────────────────────────────────────────────────────────────
    # Run
    # ──────────────────────────────────────────────────────────────────

    def run(self):
        self.root.mainloop()