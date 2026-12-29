
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


# Project schemas

class ProjectCreate(BaseModel):
    name: str = Field(min_length=1, max_length=150)
    description: str | None = None


class ProjectResponse(BaseModel):
    id: int
    name: str
    description: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# Requirement schemas

class RequirementCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str = Field(min_length=1)
    priority: Literal["low", "medium", "high", "critical"] = "medium"


class RequirementUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = Field(default=None, min_length=1)
    priority: Literal["low", "medium", "high", "critical"] | None = None


class RequirementResponse(BaseModel):
    id: int
    project_id: int
    title: str
    description: str
    priority: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
