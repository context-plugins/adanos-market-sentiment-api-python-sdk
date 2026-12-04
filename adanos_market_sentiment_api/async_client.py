from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.finance_sentiment import AsyncFinanceSentiment
from .apis.health_check import AsyncHealthCheck
from .apis.news_stocks import AsyncNewsStocks
from .apis.polymarket_stocks import AsyncPolymarketStocks
from .apis.reddit_crypto import AsyncRedditCrypto
from .apis.reddit_stocks import AsyncRedditStocks
from .apis.x_twitter_stocks import AsyncXTwitterStocks
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAdanosMarketSentimentApiClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAdanosMarketSentimentApiClient(BaseAdanosMarketSentimentApiClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        api_key_auth: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            api_key_auth=(
                AsyncApiKeyHeaderScheme("X-API-Key", api_key_auth)
                if api_key_auth is not None
                else UnconfiguredAuthScheme("api_key_auth")
            ),
        )

    @cached_property
    def finance_sentiment(self) -> AsyncFinanceSentiment:
        return AsyncFinanceSentiment(self._raw_client, self._server, self._auth)

    @cached_property
    def health_check(self) -> AsyncHealthCheck:
        return AsyncHealthCheck(self._raw_client, self._server)

    @cached_property
    def news_stocks(self) -> AsyncNewsStocks:
        return AsyncNewsStocks(self._raw_client, self._server, self._auth)

    @cached_property
    def polymarket_stocks(self) -> AsyncPolymarketStocks:
        return AsyncPolymarketStocks(self._raw_client, self._server, self._auth)

    @cached_property
    def reddit_crypto(self) -> AsyncRedditCrypto:
        return AsyncRedditCrypto(self._raw_client, self._server, self._auth)

    @cached_property
    def reddit_stocks(self) -> AsyncRedditStocks:
        return AsyncRedditStocks(self._raw_client, self._server, self._auth)

    @cached_property
    def x_twitter_stocks(self) -> AsyncXTwitterStocks:
        return AsyncXTwitterStocks(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAdanosMarketSentimentApiClient
