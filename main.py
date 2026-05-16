"""
Voice & NLP Studio — Entry Point
"""

from src.app import VoiceNLPApp


def main():
    app = VoiceNLPApp()
    app.run()


if __name__ == "__main__":
    main()