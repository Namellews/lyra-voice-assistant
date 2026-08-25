"""
Speech-to-Text: converte áudio gravado em texto.
Suporta Whisper (local, preciso) ou Vosk (local, leve).
"""

import logging
import io
import wave
import numpy as np

logger = logging.getLogger(__name__)


class SpeechToText:
    """Converte áudio em texto usando Whisper ou Vosk."""

    def __init__(self, engine: str = "whisper", model: str = "base", language: str = "pt"):
        self.engine = engine
        self.language = language
        self.model = None

        if engine == "whisper":
            import whisper
            logger.info("Carregando modelo Whisper (%s)...", model)
            self.model = whisper.load_model(model)
            logger.info("Modelo Whisper carregado.")
        elif engine == "vosk":
            from vosk import Model
            logger.info("Carregando modelo Vosk...")
            self.model = Model("vosk-model-small-pt")  # Baixar previamente
            logger.info("Modelo Vosk carregado.")
        else:
            raise ValueError(f"Engine STT desconhecido: {engine}")

    def transcribe(self, audio_bytes: bytes) -> str:
        """
        Transcreve áudio WAV em texto.

        Args:
            audio_bytes: Áudio em formato WAV (bytes)

        Returns:
            Texto transcrito
        """
        if self.engine == "whisper":
            return self._transcribe_whisper(audio_bytes)
        elif self.engine == "vosk":
            return self._transcribe_vosk(audio_bytes)

    def _transcribe_whisper(self, audio_bytes: bytes) -> str:
        """Transcreve usando OpenAI Whisper (local)."""
        # Converte bytes WAV para array numpy float32
        audio_array = self._wav_to_array(audio_bytes)
        result = self.model.transcribe(audio_array, language=self.language)
        return result["text"].strip()

    def _transcribe_vosk(self, audio_bytes: bytes) -> str:
        """Transcreve usando Vosk (local, mais leve)."""
        from vosk import KaldiRecognizer
        rec = KaldiRecognizer(self.model, 16000)

        # Processa em chunks
        chunk_size = 4000
        for i in range(0, len(audio_bytes), chunk_size):
            chunk = audio_bytes[i:i + chunk_size]
            rec.AcceptWaveform(chunk)

        result = rec.FinalResult()
        import json
        return json.loads(result).get("text", "").strip()

    def _wav_to_array(self, wav_bytes: bytes) -> np.ndarray:
        """Converte bytes WAV para array numpy float32 normalizado."""
        with wave.open(io.BytesIO(wav_bytes), "rb") as wf:
            frames = wf.readframes(wf.getnframes())
            audio = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0
        return audio
