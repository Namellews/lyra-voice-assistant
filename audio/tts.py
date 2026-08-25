"""
Text-to-Speech: converte texto da resposta em áudio e reproduz no speaker.
Suporta Piper (local, neural), gTTS (online), ou eSpeak (local, simples).
"""

import logging
import os
import tempfile
import subprocess

logger = logging.getLogger(__name__)


class TextToSpeech:
    """Converte texto em voz e reproduz no speaker."""

    def __init__(self, engine: str = "piper", language: str = "pt-BR", voice: str = "pt_BR-faber-medium"):
        self.engine = engine
        self.language = language
        self.voice = voice

        if engine == "piper":
            self._init_piper()
        elif engine == "gtts":
            from gtts import gTTS
        elif engine == "espeak":
            pass  # eSpeak é um binário do sistema
        else:
            raise ValueError(f"Engine TTS desconhecido: {engine}")

    def _init_piper(self):
        """Inicializa Piper TTS (offline, neural)."""
        # Verifica se o modelo da voz existe
        model_path = f"voices/{self.voice}.onnx"
        if not os.path.exists(model_path):
            logger.warning("Modelo Piper nao encontrado em %s. Baixe o modelo.", model_path)
        logger.info("Piper TTS inicializado com voz: %s", self.voice)

    def speak(self, text: str):
        """
        Converte texto em voz e reproduz imediatamente.

        Args:
            text: Texto a ser falado
        """
        if not text.strip():
            return

        logger.info("Falando: %s", text[:100])

        if self.engine == "piper":
            self._speak_piper(text)
        elif self.engine == "gtts":
            self._speak_gtts(text)
        elif self.engine == "espeak":
            self._speak_espeak(text)

    def _speak_piper(self, text: str):
        """Reproduz voz usando Piper TTS (offline, neural)."""
        model_path = f"voices/{self.voice}.onnx"
        output_path = os.path.join(tempfile.gettempdir(), "lyra_tts.wav")

        # Chama o binário do Piper
        cmd = [
            "piper",
            "--model", model_path,
            "--output_file", output_path,
        ]
        process = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        process.communicate(input=text.encode("utf-8"))

        # Reproduz o áudio
        self._play_audio(output_path)

    def _speak_gtts(self, text: str):
        """Reproduz voz usando Google TTS (online)."""
        from gtts import gTTS
        output_path = os.path.join(tempfile.gettempdir(), "lyra_tts.mp3")
        tts = gTTS(text=text, lang=self.language)
        tts.save(output_path)
        self._play_audio(output_path)

    def _speak_espeak(self, text: str):
        """Reproduz voz usando eSpeak (offline, simples, mais robótico)."""
        subprocess.run(["espeak", "-v", "pt-br", text], check=False)

    def _play_audio(self, file_path: str):
        """Reproduz um arquivo de áudio no speaker."""
        import playsound
        try:
            playsound.playsound(file_path)
        except Exception as e:
            logger.error("Erro ao reproduzir audio: %s", e)
            # Fallback: usa aplay (ALSA)
            subprocess.run(["aplay", file_path], check=False)
