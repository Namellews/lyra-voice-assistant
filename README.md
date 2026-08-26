# 🎙️ Lyra Voice Assistant

Assistente de voz físico integrado à API da Lyra (Base44) usando Raspberry Pi e Python.

---

## 🧠 Como Funciona (Passo a Passo)

O assistente roda em um loop contínuo no Raspberry Pi (ou PC). O fluxo completo é:

```
[Microfone] → Wake Word → Gravação → Speech-to-Text → API da Lyra → Text-to-Speech → [Speaker]
```

### 1. Wake Word — `utils/wake_word.py`

O microfone fica escutando continuamente até detectar a palavra de ativação ("Lyra").

- **Porcupine (Picovoice):** Mais preciso, baixo consumo de CPU. Requer um keyword file customizado para a palavra "Lyra".
- **Vosk:** Alternativa leve e gratuita. Reconhece a palavra em português usando o modelo `vosk-model-small-pt`.

**O que a função faz:** Fica em loop lendo áudio do microfone em chunks de 0.5s. Processa cada chunk com o detector escolhido. Quando a palavra é reconhecida, retorna e o fluxo continua.

### 2. Gravação — `audio/recorder.py`

Após a wake word, o assistente começa a gravar a fala do usuário.

**O que a função faz:**
- Abre um `InputStream` com `sounddevice` na taxa de amostragem configurada (16kHz, mono).
- Lê o áudio em chunks de 0.5s.
- Calcula o volume (RMS) de cada chunk.
- Se o volume fica abaixo do `SILENCE_THRESHOLD` por `SILENCE_DURATION` segundos consecutivos, encerra a gravação.
- Converte os frames em formato WAV (bytes) e retorna.

### 3. Speech-to-Text — `audio/stt.py`

Converte o áudio gravado em texto.

- **Whisper (OpenAI, local):** Modelo neural de alta precisão. Variantes: `tiny` (rápido, ~1GB RAM), `base` (recomendado, ~1GB RAM), `small` (~2GB RAM), `medium` (~5GB RAM). Suporta português nativamente.
- **Vosk (local, leve):** Modelo offline menor (~50MB). Ideal para Raspberry Pi Zero. Menos preciso que Whisper.

**O que a função faz:**
- Recebe os bytes WAV do recorder.
- Converte para array numpy (float32 normalizado).
- Passa pelo modelo Whisper (`model.transcribe()`) ou Vosk (`KaldiRecognizer`).
- Retorna o texto transcrito em português.

### 4. API da Lyra — `lyra/api.py`

Envia o texto transcrito para a API da Lyra (Base44 Superagent) e recebe a resposta.

**O que a função faz:**
- Faz um POST HTTP para a URL da API com o texto do usuário.
- Mantém o `conversation_id` entre chamadas para preservar o contexto da conversa.
- A Lyra processa a mensagem — pode consultar emails, calendário, rotinas, automações, notícias, e qualquer ferramenta que ela tenha acesso.
- Retorna a resposta em texto.
- Em caso de timeout ou erro, retorna uma mensagem amigável em vez de cravar.

### 5. Text-to-Speech — `audio/tts.py`

Converte a resposta da Lyra (texto) em voz e reproduz no speaker.

- **Piper TTS (local, neural):** Voz natural em português (`pt_BR-faber-medium`). Roda offline. Recomendado para melhor qualidade.
- **gTTS (Google, online):** Voz do Google Tradutor. Simples de usar, mas precisa de internet.
- **eSpeak (local, simples):** Voz robótica. Ultra leve, ideal para Pi Zero.

**O que a função faz:**
- Recebe o texto da resposta.
- Gera um arquivo de áudio (WAV ou MP3) usando o engine escolhido.
- Reproduz o arquivo no speaker usando `playsound` ou `aplay` (ALSA) como fallback.

### 6. Reprodução e Loop — `main.py`

Após falar a resposta, o loop volta ao passo 1 (Wake Word) e aguarda o próximo comando.

O `main.py` orquestra todos os módulos:
1. Inicializa recorder, STT, TTS, API e wake word detector.
2. Toca "Olá, como posso ajudar?" ao detectar a wake word.
3. Grava → transcreve → envia pra Lyra → fala a resposta.
4. Repete até `Ctrl+C`.

---

## 📁 Estrutura do Projeto

```
lyra-voice-assistant/
├── README.md
├── requirements.txt
├── config.py              # Configurações (tokens, idioma, wake word)
├── main.py                # Loop principal do assistente
├── audio/
│   ├── __init__.py
│   ├── stt.py             # Speech-to-Text (Whisper/Vosk)
│   ├── tts.py             # Text-to-Speech (Piper/gTTS/eSpeak)
│   └── recorder.py        # Captura e detecção de áudio
├── lyra/
│   ├── __init__.py
│   └── api.py             # Cliente da API da Lyra
├── utils/
│   ├── __init__.py
│   └── wake_word.py       # Detecção da palavra de ativação
└── docs/
    └── HARDWARE.md        # Lista de componentes e variantes
```

---

## 🔧 Hardware — Resumo

A lista completa com variantes e preços está em [`docs/HARDWARE.md`](docs/HARDWARE.md). Resumo:

| Componente     | Econômica              | Recomendada              | Premium                  |
|----------------|------------------------|--------------------------|--------------------------|
| **Placa**      | Pi Zero 2 W (R$80)    | Pi 4 4GB (R$250-350)    | Pi 5 8GB (R$500-650)    |
| **Microfone**  | USB genérico (R$15)   | Fifine K669B (R$80)     | ReSpeaker 4-Mic (R$150) |
| **Speaker**    | Mini USB (R$15)       | MAX98357A HAT (R$20-40) | JBL Go (R$80-150)       |
| **Cartão SD**  | 16GB (R$15)           | 32GB A2 (R$25-40)       | 64GB (R$40-60)          |
| **TOTAL**      | **~R$120-180**        | **~R$350-550**          | **~R$700-1.100**        |

> Se você tiver um PC ou notebook velho, dá pra usar sem gastar nada — é só plugar mic e speaker.

---

## 🚀 Instalação

```bash
# Clone o repositório
git clone https://github.com/Namellews/lyra-voice-assistant.git
cd lyra-voice-assistant

# Instale as dependências
pip install -r requirements.txt

# Configure seu token da API da Lyra em config.py
# Edite a linha: LYRA_API_KEY = "SEU_TOKEN_AQUI"

# Execute o assistente
python main.py
```

### Modelos de IA (baixar separadamente)

```bash
# Vosk (wake word + STT alternativo)
# Baixe em: https://alphacephei.com/vosk/models
# Extraia como: vosk-model-small-pt/

# Piper TTS (voz)
# Baixe o modelo em: https://github.com/rhasspy/piper
# Coloque em: voices/pt_BR-faber-medium.onnx
```

---

## ⚙️ Configuração

Edite `config.py` para ajustar:

| Parâmetro              | Descrição                              | Padrão           |
|------------------------|----------------------------------------|------------------|
| `LYRA_API_URL`         | URL da API da Lyra                     | (ver config.py) |
| `LYRA_API_KEY`         | Seu token de acesso                    | `"SEU_TOKEN_AQUI"` |
| `WAKE_WORD`            | Palavra de ativação                    | `"lyra"`         |
| `WAKE_WORD_SENSITIVITY`| Sensibilidade da detecção (0.0 a 1.0)  | `0.5`            |
| `STT_ENGINE`           | Engine de STT (`whisper`/`vosk`)       | `"whisper"`      |
| `STT_MODEL`            | Modelo Whisper (`tiny`/`base`/`small`) | `"base"`         |
| `TTS_ENGINE`           | Engine de TTS (`piper`/`gtts`/`espeak`) | `"piper"`        |
| `SILENCE_THRESHOLD`    | Limite de silêncio (RMS)               | `500`            |
| `SILENCE_DURATION`     | Segundos de silêncio para parar         | `2.0`            |

---

## 🔗 Links Úteis

- [Raspberry Pi OS](https://www.raspberrypi.com/software/)
- [Whisper Models](https://github.com/openai/whisper#available-models)
- [Vosk Models](https://alphacephei.com/vosk/models)
- [Piper TTS Models](https://github.com/rhasspy/piper)
- [Porcupine (Picovoice)](https://picovoice.ai/docs/quick-start/porcupine-python/)

---

## 📝 Licença

Projeto pessoal de Lucas Reuel. Sinta-se livre para usar e modificar.
