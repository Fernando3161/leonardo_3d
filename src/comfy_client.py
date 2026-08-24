"""Bounded HTTP client for ComfyUI prompt submission and history polling."""

from __future__ import annotations

import time
from typing import Any

import requests


class ComfyClient:
    def __init__(self, api_url: str, timeout_seconds: float = 30.0) -> None:
        self.api_url = api_url.rstrip("/")
        self.timeout_seconds = timeout_seconds

    def queue_prompt(self, prompt: dict[str, Any], client_id: str) -> dict[str, Any]:
        response = requests.post(
            f"{self.api_url}/prompt",
            json={"prompt": prompt, "client_id": client_id},
            timeout=self.timeout_seconds,
        )
        response.raise_for_status()
        return response.json()

    def poll_history(self, prompt_id: str, timeout_seconds: float, interval_seconds: float = 5.0) -> dict[str, Any]:
        deadline = time.monotonic() + timeout_seconds
        while time.monotonic() < deadline:
            response = requests.get(f"{self.api_url}/history/{prompt_id}", timeout=self.timeout_seconds)
            response.raise_for_status()
            history = response.json()
            if prompt_id in history:
                return history[prompt_id]
            time.sleep(interval_seconds)
        raise TimeoutError(f"Timed out after {timeout_seconds}s waiting for prompt {prompt_id}")
