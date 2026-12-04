from __future__ import annotations

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    async_json_decoder,
    json_decoder,
    raw_error_response,
    unwrap,
)
from ..errors.get_root_health_error import GetRootHealthErrorBody, get_root_health_error_mapper
from ..models.crypto_health_response import CryptoHealthResponse
from ..models.health_response import HealthResponse
from ..models.polymarket_health_response import PolymarketHealthResponse
from ..models.root_health_response import RootHealthResponse
from ..models.x_health_response import XHealthResponse
from ..server.server import Server


class HealthCheck:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = HealthCheckWithRawResponse(client, server)

    def get_health(self, *, request_options: RequestOptionsOrDict | None = None) -> HealthResponse:
        """Shows whether Reddit Stocks data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/stock/{ticker}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_health(request_options=request_options))

    def get_news_health(self, *, request_options: RequestOptionsOrDict | None = None) -> HealthResponse:
        """Shows whether News data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/stock/{ticker}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_news_health(request_options=request_options))

    def get_polymarket_health(self, *, request_options: RequestOptionsOrDict | None = None) -> PolymarketHealthResponse:
        """Shows whether Polymarket data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/stock/{ticker}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_polymarket_health(request_options=request_options))

    def get_reddit_crypto_health(self, *, request_options: RequestOptionsOrDict | None = None) -> CryptoHealthResponse:
        """Shows whether Reddit Crypto data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/token/{symbol}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_reddit_crypto_health(request_options=request_options))

    def get_root_health(self, *, request_options: RequestOptionsOrDict | None = None) -> RootHealthResponse:
        """Checks the database and data collection for every platform in one call.

        No API key needed. This check is slower than the per-platform ``/health`` endpoints, so poll those for routine
        monitoring.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: One or more platform checks failed ``error`` is ``RootHealthResponse | RawError``."""
        return unwrap(self._with_raw_response.get_root_health(request_options=request_options))

    def get_x_health(self, *, request_options: RequestOptionsOrDict | None = None) -> XHealthResponse:
        """Shows whether X/Twitter data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/stock/{ticker}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_x_health(request_options=request_options))

    @property
    def with_raw_response(self) -> HealthCheckWithRawResponse:
        return self._with_raw_response


class AsyncHealthCheck:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncHealthCheckWithRawResponse(client, server)

    async def get_health(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> HealthResponse:
        """Shows whether Reddit Stocks data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/stock/{ticker}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_health(request_options=request_options))

    async def get_news_health(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> HealthResponse:
        """Shows whether News data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/stock/{ticker}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_news_health(request_options=request_options))

    async def get_polymarket_health(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> PolymarketHealthResponse:
        """Shows whether Polymarket data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/stock/{ticker}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_polymarket_health(request_options=request_options))

    async def get_reddit_crypto_health(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CryptoHealthResponse:
        """Shows whether Reddit Crypto data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/token/{symbol}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_reddit_crypto_health(request_options=request_options))

    async def get_root_health(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> RootHealthResponse:
        """Checks the database and data collection for every platform in one call.

        No API key needed. This check is slower than the per-platform ``/health`` endpoints, so poll those for routine
        monitoring.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: One or more platform checks failed ``error`` is ``RootHealthResponse | RawError``."""
        return unwrap(await self._with_raw_response.get_root_health(request_options=request_options))

    async def get_x_health(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> XHealthResponse:
        """Shows whether X/Twitter data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/stock/{ticker}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_x_health(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncHealthCheckWithRawResponse:
        return self._with_raw_response


class HealthCheckWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_health(self, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[HealthResponse, RawError]:
        """Shows whether Reddit Stocks data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/stock/{ticker}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/stocks/v1/health"
            ),
            decoder=json_decoder[HealthResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_news_health(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[HealthResponse, RawError]:
        """Shows whether News data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/stock/{ticker}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/news/stocks/v1/health"
            ),
            decoder=json_decoder[HealthResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_polymarket_health(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[PolymarketHealthResponse, RawError]:
        """Shows whether Polymarket data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/stock/{ticker}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/polymarket/stocks/v1/health"
            ),
            decoder=json_decoder[PolymarketHealthResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_reddit_crypto_health(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CryptoHealthResponse, RawError]:
        """Shows whether Reddit Crypto data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/token/{symbol}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/crypto/v1/health"
            ),
            decoder=json_decoder[CryptoHealthResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_root_health(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RootHealthResponse, GetRootHealthErrorBody]:
        """Checks the database and data collection for every platform in one call.

        No API key needed. This check is slower than the per-platform ``/health`` endpoints, so poll those for routine
        monitoring.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api("/health"),
            decoder=json_decoder[RootHealthResponse],
            error_mapper=get_root_health_error_mapper,
            request_options=request_options,
        )

    def get_x_health(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[XHealthResponse, RawError]:
        """Shows whether X/Twitter data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/stock/{ticker}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/health"
            ),
            decoder=json_decoder[XHealthResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncHealthCheckWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_health(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[HealthResponse, RawError]:
        """Shows whether Reddit Stocks data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/stock/{ticker}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/stocks/v1/health"
            ),
            decoder=async_json_decoder[HealthResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_news_health(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[HealthResponse, RawError]:
        """Shows whether News data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/stock/{ticker}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/news/stocks/v1/health"
            ),
            decoder=async_json_decoder[HealthResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_polymarket_health(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[PolymarketHealthResponse, RawError]:
        """Shows whether Polymarket data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/stock/{ticker}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/polymarket/stocks/v1/health"
            ),
            decoder=async_json_decoder[PolymarketHealthResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_reddit_crypto_health(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CryptoHealthResponse, RawError]:
        """Shows whether Reddit Crypto data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/token/{symbol}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/crypto/v1/health"
            ),
            decoder=async_json_decoder[CryptoHealthResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_root_health(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RootHealthResponse, GetRootHealthErrorBody]:
        """Checks the database and data collection for every platform in one call.

        No API key needed. This check is slower than the per-platform ``/health`` endpoints, so poll those for routine
        monitoring.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api("/health"),
            decoder=async_json_decoder[RootHealthResponse],
            error_mapper=get_root_health_error_mapper,
            request_options=request_options,
        )

    async def get_x_health(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[XHealthResponse, RawError]:
        """Shows whether X/Twitter data collection is running and when it last ran. No API key needed.

        ``scheduler.last_scrape`` is the time of the most recent collection. For data, use ``/trending``,
        ``/stock/{ticker}`` or ``/search``.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/health"
            ),
            decoder=async_json_decoder[XHealthResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
