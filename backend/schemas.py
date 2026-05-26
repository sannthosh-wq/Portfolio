from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field, HttpUrl, field_validator


class ContactBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=120)
    email: EmailStr
    business_name: str | None = Field(default=None, max_length=160)
    project_type: str = Field(..., min_length=2, max_length=120)
    budget: str = Field(..., min_length=2, max_length=80)
    message: str = Field(..., min_length=10, max_length=3000)

    @field_validator("name", "business_name", "project_type", "budget", "message")
    @classmethod
    def clean_text(cls, value: str | None) -> str | None:
        if value is None:
            return value
        cleaned = " ".join(value.strip().split())
        return cleaned


class ContactCreate(ContactBase):
    pass


class ContactRead(ContactBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ProjectBase(BaseModel):
    title: str = Field(..., min_length=2, max_length=160)
    category: str = Field(..., min_length=2, max_length=100)
    description: str = Field(..., min_length=10, max_length=4000)
    image_url: str = Field(..., min_length=3, max_length=500)
    technologies: list[str] = Field(default_factory=list, max_length=12)
    live_url: HttpUrl | None = None

    @field_validator("title", "category", "description", "image_url")
    @classmethod
    def strip_required_text(cls, value: str) -> str:
        return " ".join(value.strip().split())

    @field_validator("technologies")
    @classmethod
    def normalize_technologies(cls, value: list[str]) -> list[str]:
        normalized = []
        for item in value:
            cleaned = " ".join(item.strip().split())
            if cleaned and cleaned not in normalized:
                normalized.append(cleaned)
        return normalized


class ProjectCreate(ProjectBase):
    pass


class ProjectUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=2, max_length=160)
    category: str | None = Field(default=None, min_length=2, max_length=100)
    description: str | None = Field(default=None, min_length=10, max_length=4000)
    image_url: str | None = Field(default=None, min_length=3, max_length=500)
    technologies: list[str] | None = Field(default=None, max_length=12)
    live_url: HttpUrl | None = None


class ProjectRead(ProjectBase):
    id: int
    live_url: str | None = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class DashboardStats(BaseModel):
    total_contacts: int
    total_projects: int
    latest_contacts: list[ContactRead]
    latest_projects: list[ProjectRead]
