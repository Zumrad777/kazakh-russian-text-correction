import time
from app.schemas import CorrectionChange, CorrectionResponse


class CorrectionService:
    def __init__(self) -> None:
        self.model_loaded = False

    def correct(self, text: str) -> CorrectionResponse:
        start_time = time.perf_counter()
        
        corrected_text = text

        processing_time_ms = (
            time.perf_counter() - start_time
        ) * 1000

        return CorrectionResponse(
            original_text=text,
            corrected_text=corrected_text,
            changes=[],
            processing_time_ms=round(processing_time_ms, 3),
        )


correction_service = CorrectionService()
```