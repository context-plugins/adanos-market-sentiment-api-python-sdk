from __future__ import annotations

from typing import TypeAlias

from pydantic import BaseModel, ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UrlTemplate, param


class DefaultConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://{defaultHost}"
    default_host: str = "www.example.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("defaultHost", self.default_host)])


class DefaultConfigDict(TypedDict):
    base_url: NotRequired[str]
    default_host: NotRequired[str]


class DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://api.adanos.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiConfigDict(TypedDict):
    base_url: NotRequired[str]


class SecondaryConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://api.adanos.org"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class SecondaryConfigDict(TypedDict):
    base_url: NotRequired[str]


class ServerConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    default: DefaultConfig = Field(default_factory=DefaultConfig)
    default_adanos_market_sentiment_api_documentation_health_check_api: (
        DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiConfig
    ) = Field(default_factory=DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiConfig)
    secondary: SecondaryConfig = Field(default_factory=SecondaryConfig)

    @classmethod
    def coerce(cls, value: ServerConfigOrDict | None) -> ServerConfig:
        if isinstance(value, cls):
            return value
        return cls.model_validate(value if value is not None else {})


class ServerConfigDict(TypedDict):
    default: NotRequired[DefaultConfigDict]
    default_adanos_market_sentiment_api_documentation_health_check_api: NotRequired[
        DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiConfigDict
    ]
    secondary: NotRequired[SecondaryConfigDict]


ServerConfigOrDict: TypeAlias = ServerConfig | ServerConfigDict
