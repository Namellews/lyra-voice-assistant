"""
Detecção de Wake Word (palavra de ativação).
Ouve continuamente até detectar a palavra "Lyra".
Suporta Porcupine (Picovoice) ou Vosk.
"""

import logging
import sounddevice as sd
import numpy as np

logger = logging.getLogger(__name__)


class WakeWordDetector:
    """Detecta a palavra de ativação continuamente."""

    def __init__(self, keyword: str = "lyra", sensitivity: float = 0.5):
        self.keyword = keyword
        self.sensitivity = sensitivity
        self.detector = None
        self._use_porcupine = False

        try:
            # Tenta usar Porcupine (Picovoice) - mais preciso
            import pvporcupine
            # Porcupine precisa de um keyword file custom ou keyword built-in
            # Como "lyra" nao e built-in, usamos Vosk como alternativa
            logger.info("Tentando Porcupine...")
            self._use_porcupine = False  # Seria True com keyword file custom
        except ImportError:
            logger.info("Porcupine nao disponivel, usando Vosk para wake word.")
            self._use_porcupine = False

        if not self._use_porcupine:
            # Usa Vosk para detectar a wake word
            from vosk import Model, KaldiRecognizer
            import json

            model_path = "vosk-model-small-pt"
            if not __import__("os").path.exists(model_path):
                logger.warning("Modelo Vosk nao encontrado. Baixe vosk-model-small-pt.")
            self.vosk_model = Model(model_path)
            self.vosk_rec = None

    def wait(self):
        """
        Fica ouvindo continuamente até detectar a wake word.
        Bloqueia até a palavra ser detectada.
        """
        logger.info("Aguardando wake word: %s", self.keyword)

        if self._use_porcupine:
            self._wait_porcupine()
        else:
            self._wait_vosk()

        logger.info("Wake word detectada!")

    def _wait_porcupine(self):
        """Detecção usando Porcupine (mais preciso, precisa de keyword file)."""
        import pvporcupine

        porcupine = pvporcupine.create(
            keywords=["picovoice"],  # Placeholder - usar keyword custom
            sensitivities=[self.sensitivity],
        )

        try:
            with sd.InputStream(
                samplerate=porcupine.sample_rate,
                channels=1,
                dtype="int16",
                blocksize=porcupine.frame_length,
            ) as stream:
                while True:
                    pcm = stream.read(porcupine.frame_length)[0]
                    keyword_index = porcupine.process(pcm.flatten().tolist())
                    if keyword_index >= 0:
                        break
        finally:
            porcupine.delete()

    def _wait_vosk(self):
        """Detecção usando Vosk (reconhece a palavra em português)."""
        from vosk import KaldiRecognizer
        import json

        rec = KaldiRecognizer(self.vosk_model, 16000)
        chunk_size = 8000  # 0.5s de áudio

        with sd.InputStream(samplerate=16000, channels=1, dtype="int16") as stream:
            while True:
                audio_chunk = stream.read(int(chunk_size / 2))[0]
                if rec.AcceptWaveform(audio_chunk.tobytes()):
                    result = json.loads(rec.Result())
                    text = result.get("text", "").lower()
                    if self.keyword.lower() in text:
                        break

    def cleanup(self):
        """Limpa recursos."""
        pass
