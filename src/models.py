
from dataclasses import dataclass

@dataclass
class CheckResult:
    name: str
    url: str
    status_code: int
    response_time: float
    success: bool
    error: str = ""
