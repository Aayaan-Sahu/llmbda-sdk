from __future__ import annotations

import os

import requests
from dotenv import load_dotenv
from requests import HTTPError


BASE_URL = "http://localhost:8000"

DEFAULT_ALLOWED_MODELS = [
    {
        "id": "cheap",
        "provider": "gemini",
        "provider_model": "gemini-2.5-flash-lite",
        "tier": "cheap",
    },
    {
        "id": "expensive",
        "provider": "gemini",
        "provider_model": "gemini-2.5-pro",
        "tier": "expensive",
    },
]


class client:
    def __init__(self, api_key: str | None = None) -> None:
        if api_key is None:
            load_dotenv()
            api_key = os.getenv("LLMBDA_API_KEY")

        if not api_key or not api_key.strip():
            raise ValueError("LLMBDA_API_KEY is required")

        self.api_key = api_key.strip()

    def optimize(self, documents: str, question: str) -> dict:
        response = requests.post(
            f"{BASE_URL}/v1/optimize",
            headers={"Authorization": f"Bearer {self.api_key}"},
            json={
                "documents": documents,
                "question": question,
                "allowed_models": DEFAULT_ALLOWED_MODELS,
            },
        )
        _raise_for_status_with_detail(response)
        return response.json()


def _raise_for_status_with_detail(response: requests.Response) -> None:
    try:
        response.raise_for_status()
    except HTTPError as exc:
        detail = _response_error_detail(response)
        if detail:
            raise HTTPError(f"{exc}; response detail: {detail}", response=response) from exc
        raise


def _response_error_detail(response: requests.Response) -> str:
    try:
        payload = response.json()
    except ValueError:
        return response.text.strip()

    detail = payload.get("detail") if isinstance(payload, dict) else payload
    return str(detail).strip()
