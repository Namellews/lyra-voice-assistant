#!/usr/bin/env python3
"""
Lyra Voice Assistant - Loop principal
Escuta a wake word, captura comandos de voz e responde usando a API da Lyra.
"""

import logging
from audio.recorder import AudioRecorder
from audio.stt import SpeechToText
from audio.tts import TextToSpeech
from lyra.api import LyraAPI
from utils.wake_word import WakeWordDetector
import config

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


def main():
    logger.info("Inicializando Lyra Voice Assistant...")

    # Inicializa os módulos
    recorder = AudioRecorder(
        sample_rate=config.SAMPLE_RATE,
        channels=config.CHANNELS,
        silence_threshold=config.SILENCE_THRESHOLD,
        silence_duration=config.SILENCE_DURATION,
    )
    stt = SpeechToText(engine=config.STT_ENGINE, model=config.STT_MODEL, language=config.STT_LANGUAGE)
    tts = TextToSpeech(engine=config.TTS_ENGINE, language=config.TTS_LANGUAGE)
    lyra = LyraAPI(api_url=config.LYRA_API_URL, api_key=config.LYRA_API_KEY)
    wake_word = WakeWordDetector(keyword=config.WAKE_WORD, sensitivity=config.WAKE_WORD_SENSITIVITY)

    logger.info("Assistente pronto! Diga %s para começar.", config.WAKE_WORD)

    try:
        while True:
            # 1. Aguarda a wake word
            logger.info("Aguardando wake word...")
            wake_word.wait()

            # 2. Feedback sonoro de ativação (beep ou voz)
            tts.speak("Ola, como posso ajudar?")

            # 3. Grava o comando do usuário
            logger.info("Gravando comando...")
            audio_data = recorder.record()

            # 4. Converte fala em texto
            logger.info("Convertendo fala em texto...")
            user_text = stt.transcribe(audio_data)
            logger.info("Usuario disse: %s", user_text)

            if not user_text.strip():
                tts.speak("Nao entendi, pode repetir?")
                continue

            # 5. Envia para a API da Lyra e recebe resposta
            logger.info("Enviando para a Lyra...")
            response_text = lyra.send_message(user_text)
            logger.info("Lyra respondeu: %s", response_text)

            # 6. Converte resposta em voz e reproduz
            tts.speak(response_text)

    except KeyboardInterrupt:
        logger.info("Encerrando assistente...")
    finally:
        wake_word.cleanup()
        recorder.cleanup()


if __name__ == "__main__":
    main()
