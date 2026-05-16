"""
Speech-to-Text module using SpeechRecognition + Google Web Speech API
"""

import threading

import speech_recognition as sr


class SpeechToText:
    """
    Handles continuous microphone listening
    using SpeechRecognition.
    """

    def __init__(self):
        self.recognizer = sr.Recognizer()

        # Recognition tuning
        self.recognizer.energy_threshold = 300
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 1.0
        self.recognizer.operation_timeout = 10

        self._stop_event = threading.Event()
        self._thread = None

        self.language = "en-US"
        self.device_index = None

        # Callbacks
        self.on_result = None
        self.on_error = None

    # ──────────────────────────────────────────────────────────────
    # Public API
    # ──────────────────────────────────────────────────────────────

    def start(
        self,
        device_index=None,
        language="en-US",
    ):
        """
        Start microphone listening.
        """

        if self._thread and self._thread.is_alive():
            return

        self.language = language
        self.device_index = device_index

        self._stop_event.clear()

        self._thread = threading.Thread(
            target=self._listen_loop,
            daemon=True,
        )

        self._thread.start()

    def stop(self):
        """
        Stop microphone listening.
        """

        self._stop_event.set()

    def is_running(self):
        return (
            self._thread is not None
            and self._thread.is_alive()
        )

    def get_microphones(self):
        """
        Return available microphone names.
        """

        return sr.Microphone.list_microphone_names()

    # ──────────────────────────────────────────────────────────────
    # Internal Logic
    # ──────────────────────────────────────────────────────────────

    def _listen_loop(self):
        try:
            with sr.Microphone(
                device_index=self.device_index
            ) as source:

                # Ambient noise calibration
                self.recognizer.adjust_for_ambient_noise(
                    source,
                    duration=2,
                )

                while not self._stop_event.is_set():
                    try:
                        audio = self.recognizer.listen(
                            source,
                            timeout=10,
                            phrase_time_limit=10,
                        )

                        self._recognize(audio)

                    except sr.WaitTimeoutError:
                        continue

        except Exception as exc:
            if self.on_error:
                self.on_error(str(exc))

    def _recognize(self, audio):
        try:
            text = self.recognizer.recognize_google(
                audio,
                language=self.language,
            )

            if text and self.on_result:
                self.on_result(
                    text,
                    is_final=True,
                )

        except sr.UnknownValueError:
            # Ignore silence / unclear speech
            pass

        except sr.RequestError as exc:
            if self.on_error:
                self.on_error(
                    f"Recognition service error: {exc}"
                )