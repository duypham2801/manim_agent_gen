import os
import logging
from typing import Optional
import requests


class VietnameseTextNormalizer:
    """
    Normalize Vietnamese text for TTS using OpenRouter models.

    It applies numerical and arithmetic disambiguation rules via an LLM prompt,
    e.g., "-1" -> "âm một" but "2 - 1" -> "hai trừ một".
    """

    def __init__(
        self,
        api_key: str,
        base_url: str,
        model: str,
        system_prompt: str,
        enabled: bool = True,
        timeout_seconds: int = 30,
    ) -> None:
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.system_prompt = system_prompt
        self.enabled = enabled
        self.timeout_seconds = timeout_seconds
        self.logger = logging.getLogger(self.__class__.__name__)

    def normalize(self, text: str) -> str:
        if not self.enabled:
            return text

        if not text or not text.strip():
            return text

        try:
            payload = {
                "model": self.model,
                "messages": [
                    {"role": "system", "content": self.system_prompt},
                    {
                        "role": "user",
                        "content": (
                            "Chuyển câu sau thành phiên âm tiếng Việt tự nhiên cho TTS. "
                            "Chỉ trả về câu đã chuẩn hoá, không giải thích.\n\n" + text
                        ),
                    },
                ],
                "temperature": 0.0,
                "max_tokens": 256,
                "response_format": {"type": "text"},
            }

            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
                "HTTP-Referer": os.environ.get("OPENROUTER_SITE_URL", "https://local"),
                "X-Title": os.environ.get("OPENROUTER_APP_NAME", "STEMViz"),
            }

            url = f"{self.base_url}/chat/completions"
            resp = requests.post(url, json=payload, headers=headers, timeout=self.timeout_seconds)
            resp.raise_for_status()
            data = resp.json()

            # OpenRouter-compatible response (OpenAI format)
            content = (
                data.get("choices", [{}])[0]
                .get("message", {})
                .get("content", "")
            )

            if not content:
                return text

            return content.strip()
        except Exception as e:
            # Fail-open: return original text to avoid breaking TTS
            self.logger.warning(f"Normalization failed, using original text: {e}")
            return text



