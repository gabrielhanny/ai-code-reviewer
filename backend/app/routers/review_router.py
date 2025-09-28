from fastapi import APIRouter
from ..schemas.review import ReviewRequest, ReviewResponse
from ..services.llm import openai_review  # ganti ini

router = APIRouter(prefix="/review", tags=["review"])

@router.post("", response_model=ReviewResponse)
def run_review(payload: ReviewRequest):
    return openai_review(payload)  # ganti ke openai


#PINTU MASUK API