"""
Captura de áudio do microfone com detecção de silêncio.
Grava até detectar que o usuário parou de falar.
"""

import sounddevice as sd
import numpy as np
import logging
import wave
import io
import config

logger = logging.getLogger(__name__)


class AudioRecorder:
    """Grava áudio do microfone até detectar silêncio."""

    def __init__(self, sample_rate: int, channels: int, silence_threshold: int, silence_duration: float):
        self.sample_rate = sample_rate
        self.channels = channels
        self.silence_threshold = silence_threshold
        self.silence_duration = silence_duration

    def record(self) -> bytes:
        """
        Grava áudio até detectar silêncio prolongado.

        Returns:
            Áudio em formato WAV (bytes)
        """
        frames = []
        silence_counter = 0
        chunk_size = int(self.sample_rate * 0.5)  # 0.5s por chunk

        logger.info("Ouvindo... (fale seu comando)")

        with sd.InputStream(samplerate=self.sample_rate, channels=self.channels, dtype="int16") as stream:
            while True:
                audio_chunk = stream.read(chunk_size)[0]
                frames.append(audio_chunk)

                # Detecta silêncio (RMS abaixo do limite)
                rms = np.sqrt(np.mean(np.square(audio_chunk.astype(np.float32))))
                volume = int(rms)

                if volume < self.silence_threshold:
                    silence_counter += 1
                    # Se silêncio por N chunks consecutivos, para gravação
                    if silence_counter > int(self.silence_duration / 0.5):
                        logger.info("Silencio detectado, parando gravacao.")
                        break
                else:
                    silence_counter = 0

        # Converte os frames em WAV bytes
        audio_array = np.concatenate(frames, axis=0)
        return self._to_wav(audio_array)

    def _to_wav(self, audio_array: np.ndarray) -> bytes:
        """Converte array numpy para bytes WAV."""
        buffer = io.BytesIO()
        with wave.open(buffer, "wb") as wf:
            wf.setnchannels(self.channels)
            wf.setsampwidth(2)  # 16-bit
            wf.setframerate(self.sample_rate)
            wf.writeframes(audio_array.tobytes())
        return buffer.getvalue()

    def cleanup(self):
        """Limpa recursos de áudio."""
        pass
