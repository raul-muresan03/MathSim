from pydantic import BaseModel, Field


class ChapterWeight(BaseModel):
    weight: float = Field(ge=0.1, le=5.0, allow_inf_nan=False)

class SimulationConfig(BaseModel):
    total_quizzes: int = Field(ge=1, le=100)
    chapters: dict[str, ChapterWeight] = Field(min_length=1, max_length=10)

class StudentAnswer(BaseModel):
    grid_id: str = Field(min_length=1, max_length=250)
    answer: str = Field(max_length=1)

class SimulationResult(BaseModel):
    session_id: str = Field(min_length=1, max_length=250)
    answers: list[StudentAnswer] = Field(max_length=100)
    elapsed_seconds: int | None = Field(default=0, ge=0, le=86400)

class LoginRequest(BaseModel):
    username: str = Field(min_length=1, max_length=250)
    password: str = Field(min_length=1, max_length=250)