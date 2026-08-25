"""
Cliente da API da Lyra (Base44 Superagent)
Envia mensagens de texto e recebe respostas processadas.
"""

import requests
import logging

logger = logging.getLogger(__name__)


class LyraAPI:
    """Cliente para comunicação com a API da Lyra."""

    def __init__(self, api_url: str, api_key: str):
        self.api_url = api_url
        self.api_key = api_key
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        }
        # Estado da conversa (session/conversation ID)
        self.conversation_id = None

    def send_message(self, text: str) -> str:
        """
        Envia um texto para a Lyra e retorna a resposta em texto.

        Args:
            text: O que o usuário disse (transcrito)

        Returns:
            A resposta da Lyra em texto
        """
        payload = {
            "message": text,
            "conversation_id": self.conversation_id,
        }

        try:
            response = requests.post(self.api_url, json=payload, headers=self.headers, timeout=30)
            response.raise_for_status()
            data = response.json()

            # Atualiza o conversation_id se retornado
            if "conversation_id" in data:
                self.conversation_id = data["conversation_id"]

            # Extrai a resposta em texto
            return data.get("response", data.get("message", "Sem resposta."))

        except requests.exceptions.Timeout:
            logger.error("Timeout ao contatar a API da Lyra")
            return "Desculpe, demorei demais para responder. Tente novamente."
        except requests.exceptions.RequestException as e:
            logger.error("Erro na API: %s", e)
            return "Ocorreu um erro de comunicacao. Verifique a conexao."

    def reset_conversation(self):
        """Inicia uma nova conversa (limpa o contexto)."""
        self.conversation_id = None
