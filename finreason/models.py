"""Send a prompt to a model. OpenAI-style servers cover OpenAI, Hugging Face and Ollama."""

from __future__ import annotations

import os
import time
from typing import Callable

BASE_URLS = {
    "openai": (None, "OPENAI_API_KEY"),
    "huggingface": ("https://router.huggingface.co/v1", "HF_TOKEN"),
    "ollama": ("http://localhost:11434/v1", None),
}


def connect(provider: str, model: str, max_tokens: int = 8000) -> Callable[[str], str]:
    """Return a function that takes a prompt and returns the full reply."""
    if provider == "anthropic":
        import anthropic
        client = anthropic.Anthropic()

        def ask(prompt: str) -> str:
            r = client.messages.create(model=model, max_tokens=max_tokens, messages=[{"role": "user", "content": prompt}])
            if r.stop_reason == "max_tokens":
                raise RuntimeError("reply was cut off, raise --max-tokens")
            return "".join(b.text for b in r.content if b.type == "text")
        return ask
    if provider not in BASE_URLS:
        raise ValueError(f"unknown provider: {provider}")
    import openai
    url, key = BASE_URLS[provider]
    client = openai.OpenAI(base_url=url, api_key=os.environ[key] if key else "unused")
    limit = {"max_completion_tokens" if provider == "openai" else "max_tokens": max_tokens}

    def ask(prompt: str) -> str:
        r = client.chat.completions.create(model=model, messages=[{"role": "user", "content": prompt}], **limit)
        if r.choices[0].finish_reason == "length":
            raise RuntimeError("reply was cut off, raise --max-tokens")
        return r.choices[0].message.content or ""
    return ask


def with_retry(ask: Callable[[str], str], prompt: str, tries: int = 3, wait: float = 2.0) -> str:
    """Retry, then raise. A failed call must never be scored as a wrong answer."""
    for i in range(tries):
        try:
            return ask(prompt)
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(wait * 2 ** i)
    raise AssertionError("unreachable")
