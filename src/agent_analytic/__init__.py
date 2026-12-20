"""Agent phân tích yêu cầu khách hàng và sinh kịch bản phát triển phần mềm."""

from .pipeline import ScenarioResult, run
from .validator import validate

__all__ = ["ScenarioResult", "run", "validate"]
__version__ = "0.1.0"
