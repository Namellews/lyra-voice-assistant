# Configurações do Lyra Voice Assistant

# API da Lyra (Base44)
LYRA_API_URL = "https://app.base44.com/api/agents/6a8da545e4d1e38a6122dc37/messages"
LYRA_API_KEY = "SEU_TOKEN_AQUI"  # Substitua pelo seu token da API

# Configurações de áudio
SAMPLE_RATE = 16000          # Taxa de amostragem do áudio
CHANNELS = 1                 # Mono
CHUNK_DURATION = 0.5         # Duração de cada chunk em segundos
SILENCE_THRESHOLD = 500     # Limite de silêncio (quanto menor, mais sensível)
SILENCE_DURATION = 2.0      # Segundos de silêncio para parar gravação

# Wake Word
WAKE_WORD = "lyra"           # Palavra de ativação
WAKE_WORD_SENSITIVITY = 0.5  # Sensibilidade da detecção (0.0 a 1.0)

# Text-to-Speech
TTS_ENGINE = "piper"         # "piper", "gtts", ou "espeak"
TTS_LANGUAGE = "pt-BR"
TTS_VOICE_PIPER = "pt_BR-faber-medium"  # Voz do Piper TTS

# Speech-to-Text
STT_ENGINE = "whisper"      # "whisper", "vosk", ou "google"
STT_MODEL = "base"          # Whisper: tiny, base, small, medium, large
STT_LANGUAGE = "pt"

# Áudio de saída
OUTPUT_DEVICE = "default"    # Dispositivo de áudio ALSA
