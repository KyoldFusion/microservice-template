from pydantic import BaseModel, EmailStr


class AppCreate(BaseModel):
    company: str
    job_role: str
    applied: bool = True


class AppOut(BaseModel):
    id: str
    company: str
    job_role: str
    applied: bool


class AppUpdate(BaseModel):
    company: str | None = None
    job_role: str | None = None
    applied: bool | None = None
