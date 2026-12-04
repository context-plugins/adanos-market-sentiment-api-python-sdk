from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sentiment_phrase_match import SentimentPhraseMatch, SentimentPhraseMatchDict


class SentimentComponentsSentimentAnalyzeResponse(SdkBaseModel):
    """Whitelisted finance sentiment engine components"""

    engine_version: str
    """Sentiment engine version"""

    vader_compound: Optional[float] = UNSET
    """VADER compound score after finance lexicon tuning"""

    roberta_score: Optional[float] = UNSET
    """RoBERTa ONNX sentiment score when ensemble inference runs"""

    emoji_score: float
    """Emoji-derived sentiment score"""

    phrase_adjustment: float
    """Directional finance phrase adjustment"""

    phrase_matches: Optional[list[SentimentPhraseMatch]] = UNSET
    """Directional finance phrases matched by the engine"""

    contextual_finance_matches: Optional[list[str]] = UNSET
    """Contextual finance phrases that dampened or informed scoring"""


class SentimentComponentsSentimentAnalyzeResponseDict(TypedDict):
    engine_version: str
    vader_compound: NotRequired[float]
    roberta_score: NotRequired[float]
    emoji_score: float
    phrase_adjustment: float
    phrase_matches: NotRequired[list[SentimentPhraseMatchDict]]
    contextual_finance_matches: NotRequired[list[str]]
