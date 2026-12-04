from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StockExplanationResponse(SdkBaseModel):
    """AI-generated trend explanation for a stock."""

    ticker: str
    """Stock ticker symbol"""

    company_name: Optional[str] = UNSET
    """Company name"""

    explanation: str
    """AI-generated explanation of why this stock is trending"""

    cached: bool
    """Whether the explanation was served from cache"""

    generated_at: str
    """Timezone-aware UTC ISO timestamp when explanation was generated"""

    model: Optional[str] = UNSET
    """LLM model used for generation"""


class StockExplanationResponseDict(TypedDict):
    ticker: str
    company_name: NotRequired[str]
    explanation: str
    cached: bool
    generated_at: str
    model: NotRequired[str]
