"""
Text-to-Speech module using pyttsx3
(fully offline, cross-platform).
"""

import threading
import pyttsx3


class TextToSpeech:
    """
    Wraps pyttsx3 for offline speech synthesis.
    All speech runs in a background thread so
    the UI remains responsive.
    """

    def __init__(self):
        self._engine: pyttsx3.Engine | None = None

        self._speech_thread: threading.Thread | None = None
        self._stop_requested = False

        self.on_start = None
        self.on_end = None
        self.on_error = None

        self._init_engine()

    # ────────────────────────────────────────────────────────────────────
    # Public API
    # ────────────────────────────────────────────────────────────────────

    def get_voices(self) -> list[dict]:
        """
        Return available system voices.
        """

        if not self._engine:
            return []

        voices = self._engine.getProperty("voices")

        result = []

        for voice in voices:
            language = ""

            if voice.languages:
                raw = voice.languages[0]

                language = (
                    raw.decode()
                    if isinstance(raw, bytes)
                    else str(raw)
                )

            result.append(
                {
                    "id": voice.id,
                    "name": voice.name,
                    "lang": language,
                }
            )

        return result

    def speak(
        self,
        text: str,
        voice_id: str | None = None,
        rate: int = 175,
        volume: float = 1.0,
    ):
        """
        Speak text asynchronously.
        """

        self.stop()

        self._stop_requested = False

        self._speech_thread = threading.Thread(
            target=self._speak_worker,
            args=(
                text,
                voice_id,
                rate,
                volume,
            ),
            daemon=True,
        )

        self._speech_thread.start()

    def stop(self):
        """
        Stop current speech.
        """

        self._stop_requested = True

        if self._engine:
            try:
                self._engine.stop()

            except Exception:
                pass

    def pause_resume(self):
        """
        pyttsx3 does not support true pause.
        Stop is used instead.
        """

        self.stop()

    def is_busy(self) -> bool:
        return (
            self._speech_thread is not None
            and self._speech_thread.is_alive()
        )

    # ────────────────────────────────────────────────────────────────────
    # Internal Logic
    # ────────────────────────────────────────────────────────────────────

    def _init_engine(self):
        try:
            self._engine = pyttsx3.init()

        except Exception as exc:
            self._engine = None

            if self.on_error:
                self.on_error(
                    f"TTS initialization failed: {exc}"
                )

    def _speak_worker(
        self,
        text: str,
        voice_id: str | None,
        rate: int,
        volume: float,
    ):
        try:
            engine = pyttsx3.init()

            engine.setProperty("rate", rate)
            engine.setProperty("volume", volume)

            if voice_id:
                engine.setProperty(
                    "voice",
                    voice_id,
                )

            def _on_start(name):
                if self.on_start:
                    self.on_start()

            def _on_end(name, completed):
                if self.on_end:
                    self.on_end()

            engine.connect(
                "started-utterance",
                _on_start,
            )

            engine.connect(
                "finished-utterance",
                _on_end,
            )

            if self._stop_requested:
                return

            engine.say(text)

            engine.runAndWait()

            engine.stop()

        except Exception as exc:
            if self.on_error:
                self.on_error(str(exc))