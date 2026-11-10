import httpx
from fastapi import APIRouter, HTTPException

from app.schemas import (
    CorrectionRequest,
    CorrectionResponse,
    HealthResponse,
    ModelHealthResponse,
    TranslationRequest,
    TranslationResponse,
)
from app.services.correction import correction_service
from app.services.translation import translation_service


router = APIRouter()


@router.get(
    "/health",
    response_model=HealthResponse,
)
async def health_check() -> HealthResponse:
    return HealthResponse(status="ok")


@router.get(
    "/api/v1/health/model",
    response_model=ModelHealthResponse,
)
async def model_health_check() -> ModelHealthResponse:
    status = (
        "ready"
        if correction_service.model_loaded
        else "not_ready"
    )

    return ModelHealthResponse(status=status)


@router.post(
    "/api/v1/correct",
    response_model=CorrectionResponse,
)
async def correct_text(
    request: CorrectionRequest,
) -> CorrectionResponse:
    return correction_service.correct(request.text)


@router.post(
    "/api/v1/translate",
    response_model=TranslationResponse,
)
async def translate_text(
    request: TranslationRequest,
) -> TranslationResponse:
    try:
        translated_text = await translation_service.translate(
            text=request.text,
            target_language=request.target_language,
        )
    except RuntimeError as exc:
        raise HTTPException(
            status_code=503,
            detail=str(exc),
        ) from exc
    except httpx.HTTPError as exc:
        raise HTTPException(
            status_code=502,
            detail="Translation provider request failed",
        ) from exc

    return TranslationResponse(
        source_text=request.text,
        target_language=request.target_language,
        translated_text=translated_text,
    )