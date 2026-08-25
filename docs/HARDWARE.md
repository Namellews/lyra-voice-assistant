# 🔧 Lista de Componentes — Lyra Voice Assistant

## Visão Geral

O assistente de voz físico precisa de:
1. **Computador de placa única** (cérebro)
2. **Microfone** (ouvidos)
3. **Speaker** (boca)
4. **Armazenamento** (memória dos modelos de IA)
5. **Fonte de alimentação** (energia)
6. **Cabo/conectores** (ligação)

---

## 1. Computador de Placa Única (SBC)

O coração do projeto. Roda o Python e os modelos de IA localmente.

| Variante | Modelo | Preço aprox. (R$) | Prós | Contras |
|----------|--------|---------------------|------|---------|
| **Econômica** | Raspberry Pi Zero 2 W | 80-120 | Muito barato, pequeno | Pouca RAM (512MB), roda só Whisper tiny |
| **Recomendada** | Raspberry Pi 4 (4GB) | 250-350 | Bom custo-benefício, roda Whisper base | Precisa de cooler |
| **Potente** | Raspberry Pi 5 (8GB) | 500-650 | Roda Whisper small com fluidez | Mais caro, mais quente |
| **Alternativa** | Orange Pi 5 (4GB) | 300-400 | Mais potente que Pi 4 | Comunidade menor |
| **PC velho** | Notebook/Mini PC antigo | 0 (você já tem) | Máxima performance | Maior consumo de energia |

> **Recomendação:** Raspberry Pi 4 (4GB) é o ponto ideal custo x benefício.

---

## 2. Microfone (Input de Voz)

Captura a voz do usuário com qualidade suficiente para STT.

| Variante | Modelo | Preço aprox. (R$) | Prós | Contras |
|----------|--------|---------------------|------|---------|
| **Econômica** | Microfone USB genérico | 15-30 | Barato, plug-and-play | Qualidade variável |
| **Recomendada** | Mini USB Mic (BOYALAP) | 25-50 | Compacto, boa captação | Sensibilidade média |
| **Qualidade** | Fifine K669B (USB) | 80-120 | Excelente captação, suprime ruído | Maior, menos discreto |
| **HAT** | ReSpeaker 2-Mic HAT | 60-100 | Monta direto no GPIO, compacto | Pinout pode conflitar |
| **Profissional** | ReSpeaker 4-Mic Array | 150-250 | Beamforming, cancela eco | Caro, overkill para uso simples |
| **Bluetooth** | Microfone Bluetooth | 40-80 | Sem fios | Latência, pode ter dropouts |

> **Recomendação:** Microfone USB (Fifine K669B ou similar) pra melhor qualidade.

---

## 3. Speaker (Saída de Voz)

Reproduz a resposta da Lyra em áudio.

| Variante | Modelo | Preço aprox. (R$) | Prós | Contras |
|----------|--------|---------------------|------|---------|
| **Econômica** | Mini Speaker USB/3.5mm | 15-30 | Barato, compacto | Som fraco, sem graves |
| **Recomendada** | Caixa Bluetooth JBL Go | 80-150 | Som claro e alto, portátil | Precisa carregar bateria |
| **HAT** | MAX98357A + Speaker 3W | 20-40 | Monta no GPIO, amplificado | Som mono, baixa potência |
| **Qualidade** | Caixa USB logitech S150 | 50-80 | Som decente, alimentação USB | Mais volumosa |
| **DIY** | Speaker 4Ω 3W + Amplificador LM386 | 10-20 | Barato, customizável | Requer montagem |

> **Recomendação:** MAX98357A (I2S HAT) para projeto compacto, JBL Go para som melhor.

---

## 4. Cartão SD / Armazenamento

Necessário para o SO e modelos de IA (Whisper ~3GB, Vosk ~50MB).

| Variante | Tipo | Preço aprox. (R$) | Prós | Contras |
|----------|------|---------------------|------|---------|
| **Mínima** | microSD 16GB Class 10 | 15-25 | Cabe o SO + Vosk | Apertado para Whisper large |
| **Recomendada** | microSD 32GB A2 | 25-40 | Espaço confortável | Um pouco mais caro |
| **Confortável** | microSD 64GB A2 | 40-60 | Sobra espaço | Pode ser overkill |
| **Premium** | SSD USB (128GB) | 80-150 | Muito mais rápido | Maior consumo, mais caro |

> **Recomendação:** microSD 32GB A2 — bom equilíbrio preço/capacidade.

---

## 5. Fonte de Alimentação

| Variante | Tipo | Preço aprox. (R$) | Prós | Contras |
|----------|------|---------------------|------|---------|
| **Pi Zero 2 W** | Fonte 5V 2.5A micro-USB | 15-25 | Barata | Baixa potência |
| **Pi 4/5** | Fonte 5V 3A USB-C (oficial) | 30-50 | Estável, recomendada | Mais cara |
| **Power Bank** | Power Bank 10.000mAh | 50-80 | Portátil, sem fio | Descarrega |

> **Recomendação:** Fonte oficial USB-C do respectivo Raspberry Pi.

---

## 6. Acessórios e Cabos

| Item | Variante | Preço (R$) |
|------|----------|-------------|
| **Cabo HDMI** | Mini HDMI (Pi Zero) / Micro HDMI (Pi 4) | 10-20 |
| **Cabo USB** | USB OTG (Pi Zero) / USB-A (Pi 4) | 5-15 |
| **Cooler/Heatsink** | Heatsink passivo / Cooler ativo | 5-25 |
| **Case/Gabinete** | Case impresso 3D / Case de plástico | 15-50 |
| **LED (opcional)** | LED + resistor (indicador de status) | 2-5 |
| **Botão (opcional)** | Push button (mute/PTT) | 2-5 |

---

## Custo Total Estimado

| Configuração | Itens | Total aprox. (R$) |
|--------------|-------|---------------------|
| **Mínima** | Pi Zero 2 W + Mic USB genérico + Mini speaker + SD 16GB | **~120-180** |
| **Recomendada** | Pi 4 4GB + Fifine K669B + MAX98357A + SD 32GB | **~350-550** |
| **Premium** | Pi 5 8GB + ReSpeaker 4-Mic + JBL Go + SD 64GB | **~700-1.100** |
| **Grátis** | PC/Notebook velho + Mic e Speaker que você tem | **~0** |

---

## Links Úteis

- [Raspberry Pi OS Download](https://www.raspberrypi.com/software/)
- [Whisper Models](https://github.com/openai/whisper#available-models)
- [Vosk Models](https://alphacephei.com/vosk/models)
- [Piper TTS Models](https://github.com/rhasspy/piper)
- [Porcupine (Picovoice)](https://picovoice.ai/docs/quick-start/porcupine-python/)
