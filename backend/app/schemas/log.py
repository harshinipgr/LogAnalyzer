from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field


class Severity(str, Enum):
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogIn(BaseModel):
    timestamp: datetime
    severity: Severity
    service: str = Field(min_length=1, max_length=100)
    message: str = Field(min_length=1)
    exception_type: str | None = None