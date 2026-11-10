import httpx

from app.core.config import settings


class TranslationService:
    async def translate(
        self,
        text: str,
        target_language: str,
    ) -> str:
        if not settings.translation_api_url:
            raise RuntimeError(
                "Translation API is not configured"
            )

        headers = {}

        if settings.translation_api_key:
            headers["Authorization"] = (
                f"Bearer {settings.translation_api_key}"
            )

        payload = {
            "text": text,
            "target_language": target_language,
        }

        timeout = httpx.Timeout(30.0)

        async with httpx.AsyncClient(
            timeout=timeout
        ) as client:
            response = await client.post(
                settings.translation_api_url,
                json=payload,
                headers=headers,
            )

            response.raise_for_status()
            data = response.json()

        translated_text = data.get("translated_text")

        if not isinstance(translated_text, str):
            raise RuntimeError(
                "Translation API returned an invalid response"
            )

        return translated_text


translation_service = TranslationService()