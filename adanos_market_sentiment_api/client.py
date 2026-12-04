from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.finance_sentiment import FinanceSentiment
from .apis.health_check import HealthCheck
from .apis.news_stocks import NewsStocks
from .apis.polymarket_stocks import PolymarketStocks
from .apis.reddit_crypto import RedditCrypto
from .apis.reddit_stocks import RedditStocks
from .apis.x_twitter_stocks import XTwitterStocks
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAdanosMarketSentimentApiClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AdanosMarketSentimentApiClient(BaseAdanosMarketSentimentApiClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        api_key_auth: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AdanosMarketSentimentApiClient/1.50.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "1.50.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if api_key_auth is None:
            api_key_auth = os.environ.get("ADANOS_MARKET_SENTIMENT_API_API_KEY_AUTH", "").strip() or None
        self._auth = AuthSchemes(
            api_key_auth=(
                ApiKeyHeaderScheme("X-API-Key", api_key_auth)
                if api_key_auth is not None
                else UnconfiguredAuthScheme("api_key_auth")
            ),
        )

    @cached_property
    def finance_sentiment(self) -> FinanceSentiment:
        return FinanceSentiment(self._raw_client, self._server, self._auth)

    @cached_property
    def health_check(self) -> HealthCheck:
        return HealthCheck(self._raw_client, self._server)

    @cached_property
    def news_stocks(self) -> NewsStocks:
        return NewsStocks(self._raw_client, self._server, self._auth)

    @cached_property
    def polymarket_stocks(self) -> PolymarketStocks:
        return PolymarketStocks(self._raw_client, self._server, self._auth)

    @cached_property
    def reddit_crypto(self) -> RedditCrypto:
        return RedditCrypto(self._raw_client, self._server, self._auth)

    @cached_property
    def reddit_stocks(self) -> RedditStocks:
        return RedditStocks(self._raw_client, self._server, self._auth)

    @cached_property
    def x_twitter_stocks(self) -> XTwitterStocks:
        return XTwitterStocks(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AdanosMarketSentimentApiClient
