from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    Date,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.compare_x_stocks_error import CompareXStocksErrorBody, compare_x_stocks_error_mapper
from ..errors.get_x_market_sentiment_error import GetXMarketSentimentErrorBody, get_x_market_sentiment_error_mapper
from ..errors.get_x_stats_error import GetXStatsErrorBody, get_x_stats_error_mapper
from ..errors.get_x_stock_explanation_error import GetXStockExplanationErrorBody, get_x_stock_explanation_error_mapper
from ..errors.get_x_stock_raw_mentions_error import GetXStockRawMentionsErrorBody, get_x_stock_raw_mentions_error_mapper
from ..errors.get_x_stock_sentiment_error import GetXStockSentimentErrorBody, get_x_stock_sentiment_error_mapper
from ..errors.get_x_trending_countries_error import (
    GetXTrendingCountriesErrorBody,
    get_x_trending_countries_error_mapper,
)
from ..errors.get_x_trending_sectors_error import GetXTrendingSectorsErrorBody, get_x_trending_sectors_error_mapper
from ..errors.get_x_trending_stocks_error import GetXTrendingStocksErrorBody, get_x_trending_stocks_error_mapper
from ..errors.search_x_stocks_error import SearchXStocksErrorBody, search_x_stocks_error_mapper
from ..models.enums.type import TypeOrStr
from ..models.stock_explanation_response import StockExplanationResponse
from ..models.x_compare_response import XCompareResponse
from ..models.x_market_sentiment_response import XMarketSentimentResponse
from ..models.x_raw_mentions_response import XRawMentionsResponse
from ..models.x_search_response import XSearchResponse
from ..models.x_stats_response import XStatsResponse
from ..models.x_stock_detail_response import XStockDetailResponse
from ..models.x_trending_country import XTrendingCountry
from ..models.x_trending_sector import XTrendingSector
from ..models.x_trending_stock import XTrendingStock
from ..server.server import Server


class XTwitterStocks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = XTwitterStocksWithRawResponse(client, server, auth)

    def compare_x_stocks(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> XCompareResponse:
        """Compare up to 10 stocks side by side using X/Twitter metrics over the same UTC calendar-day period.

        Use it for watchlists: one compact row per ticker. Results are sorted by ``buzz_score`` descending and include
        ``trend``, ``trend_history``, ``mentions``, ``unique_tweets``, ``sentiment_score``, ``bullish_pct``,
        ``bearish_pct`` and ``total_upvotes``. ``trend`` is activity momentum over the current 3 UTC days vs previous 3
        UTC days using mentions, likes and author breadth; not price movement. For ``from``/``to``, anchors at ``to``
        (or now when ``to`` is today). Each requested ticker gets one row. Tickers without activity in the period,
        including unsupported ones, return zeroed metrics. Unsupported tickers have no company name; use ``/search`` to
        check support.

        Args:
            tickers: Comma-separated list of ticker symbols (e.g., TSLA,NVDA,AMD)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded Invalid compare item
                list ``error`` is ``CompareLimitError | ErrorResponse | HistoricalLimitError |
                Response422ComparexstocksCompareXStocks | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.compare_x_stocks(tickers, from_=from_, to=to, request_options=request_options)
        )

    def get_x_market_sentiment(
        self, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> XMarketSentimentResponse:
        """Returns one reading for all X/Twitter stock discussion: overall buzz, sentiment split, activity trend,
        breadth and the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall X stock discussion with its own trailing 90-day baseline:
        - around ``50`` = normal X market activity
        - higher = more active than usual
        - lower = quieter than usual

        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
        author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

        Use ``sentiment_score``, ``bullish_pct`` and ``bearish_pct`` for direction.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError | Response422GetxmarketsentimentGetXMarketSentiment |
                RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_x_market_sentiment(from_=from_, to=to, request_options=request_options)
        )

    def get_x_stats(self, *, request_options: RequestOptionsOrDict | None = None) -> XStatsResponse:
        """Returns high-level coverage and freshness metrics for the X/Twitter dataset.

        Includes:
        - total X mentions in the database
        - number of unique tickers with X mentions
        - today's UTC X mention and distinct ticker counts
        - supported ticker count from the reference universe

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Rate limit exceeded Database temporarily unavailable Analytics request
                deadline exceeded ``error`` is ``ErrorResponse | RateLimitError | RawError``."""
        return unwrap(self._with_raw_response.get_x_stats(request_options=request_options))

    def get_x_stock_explanation(
        self, ticker: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> StockExplanationResponse:
        """Returns an AI-generated explanation for why a stock is trending on X/Twitter, anchored to tweet evidence with
        other platforms used only as cross-check context.

        **Includes:**
        - ``explanation``: 1-2 sentence summary of why the stock is trending
        - ``cached``: whether this was served from cache
        - ``generated_at``: when the explanation was generated
        - ``model``: the language model that wrote the explanation

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Explanation or database service unavailable Analytics request deadline exceeded Resource not
                found or no data available for the requested asset/window ``error`` is ``ErrorResponse |
                HistoricalLimitError | Response422GetxstockexplanationGetXStockExplanation | RateLimitError | Any |
                RawError``."""
        return unwrap(self._with_raw_response.get_x_stock_explanation(ticker, request_options=request_options))

    def get_x_stock_raw_mentions(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> XRawMentionsResponse:
        """Returns raw tweet rows for a specific ticker within the live raw-data retention window. **Professional
        account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - tweet-level snippets
        - original timestamps
        - engagement counters on the raw rows

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - empty result sets return ``200`` with ``results=[]``

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, $AAPL, BRK.A)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw tweet rows to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError | Response422GetxstockrawmentionsGetXStockRawMentions |
                RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_x_stock_raw_mentions(
                ticker, from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def get_x_stock_sentiment(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> XStockDetailResponse:
        """Returns the X/Twitter report for one stock ticker.

        **Includes:**
        - ``buzz_score``: normalized X/Twitter activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
            author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_tweets``, ``total_upvotes``: volume and engagement signals
        - ``daily_trend``: daily X/Twitter activity and sentiment values
        - ``top_tweets``: representative high-engagement tweets from the selected period

        Returns ``200`` with ``found: false`` when the ticker is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the ticker is unsupported.

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, $AAPL, BRK.A)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded Unsupported ticker
                ``error`` is ``ErrorResponse | HistoricalLimitError | UnsupportedAssetError |
                Response422GetxstocksentimentGetXStockSentiment | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_x_stock_sentiment(ticker, from_=from_, to=to, request_options=request_options)
        )

    def get_x_trending_countries(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[XTrendingCountry]:
        """Returns the countries with the strongest aggregated X/Twitter stock discussion in the selected period, ranked
        by ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
            author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``total_upvotes``: volume and engagement signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the country result
        - ``trend_history``: independent daily country buzz scores, oldest to newest; length is max(requested days, 7);
            the live final value describes today so far and can differ from period ``buzz_score``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError | Response422GetxtrendingcountriesGetXTrendingCountries |
                RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_x_trending_countries(
                from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def get_x_trending_sectors(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[XTrendingSector]:
        """Returns the sectors with the strongest aggregated X/Twitter stock discussion in the selected period, ranked
        by ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
            author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``total_upvotes``: volume and engagement signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the sector result
        - ``trend_history``: independent daily sector buzz scores, oldest to newest; length is max(requested days, 7);
            the live final value describes today so far and can differ from period ``buzz_score``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError | Response422GetxtrendingsectorsGetXTrendingSectors |
                RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_x_trending_sectors(
                from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def get_x_trending_stocks(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[XTrendingStock]:
        """Returns the stocks with the strongest X/Twitter discussion activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
            author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_tweets``, ``total_upvotes``: volume and engagement signals
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value
            describes today so far and can differ from the selected-period ``buzz_score``; missing days are ``0.0``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum stocks to return
            offset: Number of items to skip for pagination
            type_: Filter by asset type. Omit or use 'all' for all assets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError | Response422GetxtrendingstocksGetXTrendingStocks |
                RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_x_trending_stocks(
                from_=from_, to=to, limit=limit, offset=offset, type_=type_, request_options=request_options
            ),
        )

    def search_x_stocks(
        self, q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None
    ) -> XSearchResponse:
        """Search stocks by ticker, company name or alias in the X/Twitter universe. Results prioritize exact ticker
        matches first, then prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC
        calendar days.

        Args:
            q: Search query (minimum 2 non-$ characters after trimming)
            limit: Maximum number of results to return
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Rate limit exceeded Database temporarily unavailable Analytics request
                deadline exceeded Invalid search query parameters ``error`` is ``ErrorResponse |
                Response422SearchxstocksSearchXStocks | RateLimitError | RawError``."""
        return unwrap(self._with_raw_response.search_x_stocks(q, limit=limit, request_options=request_options))

    @property
    def with_raw_response(self) -> XTwitterStocksWithRawResponse:
        return self._with_raw_response


class AsyncXTwitterStocks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncXTwitterStocksWithRawResponse(client, server, auth)

    async def compare_x_stocks(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> XCompareResponse:
        """Compare up to 10 stocks side by side using X/Twitter metrics over the same UTC calendar-day period.

        Use it for watchlists: one compact row per ticker. Results are sorted by ``buzz_score`` descending and include
        ``trend``, ``trend_history``, ``mentions``, ``unique_tweets``, ``sentiment_score``, ``bullish_pct``,
        ``bearish_pct`` and ``total_upvotes``. ``trend`` is activity momentum over the current 3 UTC days vs previous 3
        UTC days using mentions, likes and author breadth; not price movement. For ``from``/``to``, anchors at ``to``
        (or now when ``to`` is today). Each requested ticker gets one row. Tickers without activity in the period,
        including unsupported ones, return zeroed metrics. Unsupported tickers have no company name; use ``/search`` to
        check support.

        Args:
            tickers: Comma-separated list of ticker symbols (e.g., TSLA,NVDA,AMD)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded Invalid compare item
                list ``error`` is ``CompareLimitError | ErrorResponse | HistoricalLimitError |
                Response422ComparexstocksCompareXStocks | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.compare_x_stocks(tickers, from_=from_, to=to, request_options=request_options)
        )

    async def get_x_market_sentiment(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> XMarketSentimentResponse:
        """Returns one reading for all X/Twitter stock discussion: overall buzz, sentiment split, activity trend,
        breadth and the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall X stock discussion with its own trailing 90-day baseline:
        - around ``50`` = normal X market activity
        - higher = more active than usual
        - lower = quieter than usual

        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
        author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

        Use ``sentiment_score``, ``bullish_pct`` and ``bearish_pct`` for direction.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError | Response422GetxmarketsentimentGetXMarketSentiment |
                RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_x_market_sentiment(from_=from_, to=to, request_options=request_options)
        )

    async def get_x_stats(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> XStatsResponse:
        """Returns high-level coverage and freshness metrics for the X/Twitter dataset.

        Includes:
        - total X mentions in the database
        - number of unique tickers with X mentions
        - today's UTC X mention and distinct ticker counts
        - supported ticker count from the reference universe

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Rate limit exceeded Database temporarily unavailable Analytics request
                deadline exceeded ``error`` is ``ErrorResponse | RateLimitError | RawError``."""
        return unwrap(await self._with_raw_response.get_x_stats(request_options=request_options))

    async def get_x_stock_explanation(
        self, ticker: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StockExplanationResponse:
        """Returns an AI-generated explanation for why a stock is trending on X/Twitter, anchored to tweet evidence with
        other platforms used only as cross-check context.

        **Includes:**
        - ``explanation``: 1-2 sentence summary of why the stock is trending
        - ``cached``: whether this was served from cache
        - ``generated_at``: when the explanation was generated
        - ``model``: the language model that wrote the explanation

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Explanation or database service unavailable Analytics request deadline exceeded Resource not
                found or no data available for the requested asset/window ``error`` is ``ErrorResponse |
                HistoricalLimitError | Response422GetxstockexplanationGetXStockExplanation | RateLimitError | Any |
                RawError``."""
        return unwrap(await self._with_raw_response.get_x_stock_explanation(ticker, request_options=request_options))

    async def get_x_stock_raw_mentions(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> XRawMentionsResponse:
        """Returns raw tweet rows for a specific ticker within the live raw-data retention window. **Professional
        account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - tweet-level snippets
        - original timestamps
        - engagement counters on the raw rows

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - empty result sets return ``200`` with ``results=[]``

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, $AAPL, BRK.A)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw tweet rows to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError | Response422GetxstockrawmentionsGetXStockRawMentions |
                RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_x_stock_raw_mentions(
                ticker, from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def get_x_stock_sentiment(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> XStockDetailResponse:
        """Returns the X/Twitter report for one stock ticker.

        **Includes:**
        - ``buzz_score``: normalized X/Twitter activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
            author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_tweets``, ``total_upvotes``: volume and engagement signals
        - ``daily_trend``: daily X/Twitter activity and sentiment values
        - ``top_tweets``: representative high-engagement tweets from the selected period

        Returns ``200`` with ``found: false`` when the ticker is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the ticker is unsupported.

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, $AAPL, BRK.A)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded Unsupported ticker
                ``error`` is ``ErrorResponse | HistoricalLimitError | UnsupportedAssetError |
                Response422GetxstocksentimentGetXStockSentiment | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_x_stock_sentiment(
                ticker, from_=from_, to=to, request_options=request_options
            ),
        )

    async def get_x_trending_countries(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[XTrendingCountry]:
        """Returns the countries with the strongest aggregated X/Twitter stock discussion in the selected period, ranked
        by ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
            author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``total_upvotes``: volume and engagement signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the country result
        - ``trend_history``: independent daily country buzz scores, oldest to newest; length is max(requested days, 7);
            the live final value describes today so far and can differ from period ``buzz_score``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError | Response422GetxtrendingcountriesGetXTrendingCountries |
                RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_x_trending_countries(
                from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def get_x_trending_sectors(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[XTrendingSector]:
        """Returns the sectors with the strongest aggregated X/Twitter stock discussion in the selected period, ranked
        by ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
            author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``total_upvotes``: volume and engagement signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the sector result
        - ``trend_history``: independent daily sector buzz scores, oldest to newest; length is max(requested days, 7);
            the live final value describes today so far and can differ from period ``buzz_score``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError | Response422GetxtrendingsectorsGetXTrendingSectors |
                RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_x_trending_sectors(
                from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def get_x_trending_stocks(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[XTrendingStock]:
        """Returns the stocks with the strongest X/Twitter discussion activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
            author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_tweets``, ``total_upvotes``: volume and engagement signals
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value
            describes today so far and can differ from the selected-period ``buzz_score``; missing days are ``0.0``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum stocks to return
            offset: Number of items to skip for pagination
            type_: Filter by asset type. Omit or use 'all' for all assets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError | Response422GetxtrendingstocksGetXTrendingStocks |
                RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_x_trending_stocks(
                from_=from_, to=to, limit=limit, offset=offset, type_=type_, request_options=request_options
            ),
        )

    async def search_x_stocks(
        self, q: str, *, limit: int | None = 20, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> XSearchResponse:
        """Search stocks by ticker, company name or alias in the X/Twitter universe. Results prioritize exact ticker
        matches first, then prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC
        calendar days.

        Args:
            q: Search query (minimum 2 non-$ characters after trimming)
            limit: Maximum number of results to return
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Rate limit exceeded Database temporarily unavailable Analytics request
                deadline exceeded Invalid search query parameters ``error`` is ``ErrorResponse |
                Response422SearchxstocksSearchXStocks | RateLimitError | RawError``."""
        return unwrap(await self._with_raw_response.search_x_stocks(q, limit=limit, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncXTwitterStocksWithRawResponse:
        return self._with_raw_response


class XTwitterStocksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def compare_x_stocks(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[XCompareResponse, CompareXStocksErrorBody]:
        """Compare up to 10 stocks side by side using X/Twitter metrics over the same UTC calendar-day period.

        Use it for watchlists: one compact row per ticker. Results are sorted by ``buzz_score`` descending and include
        ``trend``, ``trend_history``, ``mentions``, ``unique_tweets``, ``sentiment_score``, ``bullish_pct``,
        ``bearish_pct`` and ``total_upvotes``. ``trend`` is activity momentum over the current 3 UTC days vs previous 3
        UTC days using mentions, likes and author breadth; not price movement. For ``from``/``to``, anchors at ``to``
        (or now when ``to`` is today). Each requested ticker gets one row. Tickers without activity in the period,
        including unsupported ones, return zeroed metrics. Unsupported tickers have no company name; use ``/search`` to
        check support.

        Args:
            tickers: Comma-separated list of ticker symbols (e.g., TSLA,NVDA,AMD)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/compare"
            ),
            query_params=[
                param[str]("tickers", tickers),
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[XCompareResponse],
            error_mapper=compare_x_stocks_error_mapper,
            request_options=request_options,
        )

    def get_x_market_sentiment(
        self, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[XMarketSentimentResponse, GetXMarketSentimentErrorBody]:
        """Returns one reading for all X/Twitter stock discussion: overall buzz, sentiment split, activity trend,
        breadth and the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall X stock discussion with its own trailing 90-day baseline:
        - around ``50`` = normal X market activity
        - higher = more active than usual
        - lower = quieter than usual

        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
        author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

        Use ``sentiment_score``, ``bullish_pct`` and ``bearish_pct`` for direction.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/market-sentiment"
            ),
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[XMarketSentimentResponse],
            error_mapper=get_x_market_sentiment_error_mapper,
            request_options=request_options,
        )

    def get_x_stats(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[XStatsResponse, GetXStatsErrorBody]:
        """Returns high-level coverage and freshness metrics for the X/Twitter dataset.

        Includes:
        - total X mentions in the database
        - number of unique tickers with X mentions
        - today's UTC X mention and distinct ticker counts
        - supported ticker count from the reference universe

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/stats"
            ),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[XStatsResponse],
            error_mapper=get_x_stats_error_mapper,
            request_options=request_options,
        )

    def get_x_stock_explanation(
        self, ticker: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StockExplanationResponse, GetXStockExplanationErrorBody]:
        """Returns an AI-generated explanation for why a stock is trending on X/Twitter, anchored to tweet evidence with
        other platforms used only as cross-check context.

        **Includes:**
        - ``explanation``: 1-2 sentence summary of why the stock is trending
        - ``cached``: whether this was served from cache
        - ``generated_at``: when the explanation was generated
        - ``model``: the language model that wrote the explanation

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/stock/{ticker}/explain"
            ),
            path_params=[param[str]("ticker", ticker)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[StockExplanationResponse],
            error_mapper=get_x_stock_explanation_error_mapper,
            request_options=request_options,
        )

    def get_x_stock_raw_mentions(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[XRawMentionsResponse, GetXStockRawMentionsErrorBody]:
        """Returns raw tweet rows for a specific ticker within the live raw-data retention window. **Professional
        account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - tweet-level snippets
        - original timestamps
        - engagement counters on the raw rows

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - empty result sets return ``200`` with ``results=[]``

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, $AAPL, BRK.A)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw tweet rows to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/stock/{ticker}/mentions"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[XRawMentionsResponse],
            error_mapper=get_x_stock_raw_mentions_error_mapper,
            request_options=request_options,
        )

    def get_x_stock_sentiment(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[XStockDetailResponse, GetXStockSentimentErrorBody]:
        """Returns the X/Twitter report for one stock ticker.

        **Includes:**
        - ``buzz_score``: normalized X/Twitter activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
            author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_tweets``, ``total_upvotes``: volume and engagement signals
        - ``daily_trend``: daily X/Twitter activity and sentiment values
        - ``top_tweets``: representative high-engagement tweets from the selected period

        Returns ``200`` with ``found: false`` when the ticker is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the ticker is unsupported.

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, $AAPL, BRK.A)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/stock/{ticker}"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[XStockDetailResponse],
            error_mapper=get_x_stock_sentiment_error_mapper,
            request_options=request_options,
        )

    def get_x_trending_countries(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[XTrendingCountry], GetXTrendingCountriesErrorBody]:
        """Returns the countries with the strongest aggregated X/Twitter stock discussion in the selected period, ranked
        by ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
            author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``total_upvotes``: volume and engagement signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the country result
        - ``trend_history``: independent daily country buzz scores, oldest to newest; length is max(requested days, 7);
            the live final value describes today so far and can differ from period ``buzz_score``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/trending/countries"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[list[XTrendingCountry]],
            error_mapper=get_x_trending_countries_error_mapper,
            request_options=request_options,
        )

    def get_x_trending_sectors(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[XTrendingSector], GetXTrendingSectorsErrorBody]:
        """Returns the sectors with the strongest aggregated X/Twitter stock discussion in the selected period, ranked
        by ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
            author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``total_upvotes``: volume and engagement signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the sector result
        - ``trend_history``: independent daily sector buzz scores, oldest to newest; length is max(requested days, 7);
            the live final value describes today so far and can differ from period ``buzz_score``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/trending/sectors"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[list[XTrendingSector]],
            error_mapper=get_x_trending_sectors_error_mapper,
            request_options=request_options,
        )

    def get_x_trending_stocks(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[XTrendingStock], GetXTrendingStocksErrorBody]:
        """Returns the stocks with the strongest X/Twitter discussion activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
            author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_tweets``, ``total_upvotes``: volume and engagement signals
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value
            describes today so far and can differ from the selected-period ``buzz_score``; missing days are ``0.0``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum stocks to return
            offset: Number of items to skip for pagination
            type_: Filter by asset type. Omit or use 'all' for all assets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/trending"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[TypeOrStr | None]("type", type_),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[list[XTrendingStock]],
            error_mapper=get_x_trending_stocks_error_mapper,
            request_options=request_options,
        )

    def search_x_stocks(
        self, q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[XSearchResponse, SearchXStocksErrorBody]:
        """Search stocks by ticker, company name or alias in the X/Twitter universe. Results prioritize exact ticker
        matches first, then prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC
        calendar days.

        Args:
            q: Search query (minimum 2 non-$ characters after trimming)
            limit: Maximum number of results to return
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/search"
            ),
            query_params=[param[str]("q", q), param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[XSearchResponse],
            error_mapper=search_x_stocks_error_mapper,
            request_options=request_options,
        )


class AsyncXTwitterStocksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def compare_x_stocks(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[XCompareResponse, CompareXStocksErrorBody]:
        """Compare up to 10 stocks side by side using X/Twitter metrics over the same UTC calendar-day period.

        Use it for watchlists: one compact row per ticker. Results are sorted by ``buzz_score`` descending and include
        ``trend``, ``trend_history``, ``mentions``, ``unique_tweets``, ``sentiment_score``, ``bullish_pct``,
        ``bearish_pct`` and ``total_upvotes``. ``trend`` is activity momentum over the current 3 UTC days vs previous 3
        UTC days using mentions, likes and author breadth; not price movement. For ``from``/``to``, anchors at ``to``
        (or now when ``to`` is today). Each requested ticker gets one row. Tickers without activity in the period,
        including unsupported ones, return zeroed metrics. Unsupported tickers have no company name; use ``/search`` to
        check support.

        Args:
            tickers: Comma-separated list of ticker symbols (e.g., TSLA,NVDA,AMD)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/compare"
            ),
            query_params=[
                param[str]("tickers", tickers),
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[XCompareResponse],
            error_mapper=compare_x_stocks_error_mapper,
            request_options=request_options,
        )

    async def get_x_market_sentiment(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[XMarketSentimentResponse, GetXMarketSentimentErrorBody]:
        """Returns one reading for all X/Twitter stock discussion: overall buzz, sentiment split, activity trend,
        breadth and the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall X stock discussion with its own trailing 90-day baseline:
        - around ``50`` = normal X market activity
        - higher = more active than usual
        - lower = quieter than usual

        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
        author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

        Use ``sentiment_score``, ``bullish_pct`` and ``bearish_pct`` for direction.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/market-sentiment"
            ),
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[XMarketSentimentResponse],
            error_mapper=get_x_market_sentiment_error_mapper,
            request_options=request_options,
        )

    async def get_x_stats(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[XStatsResponse, GetXStatsErrorBody]:
        """Returns high-level coverage and freshness metrics for the X/Twitter dataset.

        Includes:
        - total X mentions in the database
        - number of unique tickers with X mentions
        - today's UTC X mention and distinct ticker counts
        - supported ticker count from the reference universe

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/stats"
            ),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[XStatsResponse],
            error_mapper=get_x_stats_error_mapper,
            request_options=request_options,
        )

    async def get_x_stock_explanation(
        self, ticker: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StockExplanationResponse, GetXStockExplanationErrorBody]:
        """Returns an AI-generated explanation for why a stock is trending on X/Twitter, anchored to tweet evidence with
        other platforms used only as cross-check context.

        **Includes:**
        - ``explanation``: 1-2 sentence summary of why the stock is trending
        - ``cached``: whether this was served from cache
        - ``generated_at``: when the explanation was generated
        - ``model``: the language model that wrote the explanation

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/stock/{ticker}/explain"
            ),
            path_params=[param[str]("ticker", ticker)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[StockExplanationResponse],
            error_mapper=get_x_stock_explanation_error_mapper,
            request_options=request_options,
        )

    async def get_x_stock_raw_mentions(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[XRawMentionsResponse, GetXStockRawMentionsErrorBody]:
        """Returns raw tweet rows for a specific ticker within the live raw-data retention window. **Professional
        account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - tweet-level snippets
        - original timestamps
        - engagement counters on the raw rows

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - empty result sets return ``200`` with ``results=[]``

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, $AAPL, BRK.A)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw tweet rows to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/stock/{ticker}/mentions"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[XRawMentionsResponse],
            error_mapper=get_x_stock_raw_mentions_error_mapper,
            request_options=request_options,
        )

    async def get_x_stock_sentiment(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[XStockDetailResponse, GetXStockSentimentErrorBody]:
        """Returns the X/Twitter report for one stock ticker.

        **Includes:**
        - ``buzz_score``: normalized X/Twitter activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
            author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_tweets``, ``total_upvotes``: volume and engagement signals
        - ``daily_trend``: daily X/Twitter activity and sentiment values
        - ``top_tweets``: representative high-engagement tweets from the selected period

        Returns ``200`` with ``found: false`` when the ticker is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the ticker is unsupported.

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, $AAPL, BRK.A)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/stock/{ticker}"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[XStockDetailResponse],
            error_mapper=get_x_stock_sentiment_error_mapper,
            request_options=request_options,
        )

    async def get_x_trending_countries(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[XTrendingCountry], GetXTrendingCountriesErrorBody]:
        """Returns the countries with the strongest aggregated X/Twitter stock discussion in the selected period, ranked
        by ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
            author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``total_upvotes``: volume and engagement signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the country result
        - ``trend_history``: independent daily country buzz scores, oldest to newest; length is max(requested days, 7);
            the live final value describes today so far and can differ from period ``buzz_score``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/trending/countries"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[list[XTrendingCountry]],
            error_mapper=get_x_trending_countries_error_mapper,
            request_options=request_options,
        )

    async def get_x_trending_sectors(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[XTrendingSector], GetXTrendingSectorsErrorBody]:
        """Returns the sectors with the strongest aggregated X/Twitter stock discussion in the selected period, ranked
        by ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
            author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``total_upvotes``: volume and engagement signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the sector result
        - ``trend_history``: independent daily sector buzz scores, oldest to newest; length is max(requested days, 7);
            the live final value describes today so far and can differ from period ``buzz_score``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/trending/sectors"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[list[XTrendingSector]],
            error_mapper=get_x_trending_sectors_error_mapper,
            request_options=request_options,
        )

    async def get_x_trending_stocks(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[XTrendingStock], GetXTrendingStocksErrorBody]:
        """Returns the stocks with the strongest X/Twitter discussion activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and
            author breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_tweets``, ``total_upvotes``: volume and engagement signals
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value
            describes today so far and can differ from the selected-period ``buzz_score``; missing days are ``0.0``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum stocks to return
            offset: Number of items to skip for pagination
            type_: Filter by asset type. Omit or use 'all' for all assets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/trending"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[TypeOrStr | None]("type", type_),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[list[XTrendingStock]],
            error_mapper=get_x_trending_stocks_error_mapper,
            request_options=request_options,
        )

    async def search_x_stocks(
        self, q: str, *, limit: int | None = 20, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[XSearchResponse, SearchXStocksErrorBody]:
        """Search stocks by ticker, company name or alias in the X/Twitter universe. Results prioritize exact ticker
        matches first, then prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC
        calendar days.

        Args:
            q: Search query (minimum 2 non-$ characters after trimming)
            limit: Maximum number of results to return
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/x/stocks/v1/search"
            ),
            query_params=[param[str]("q", q), param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[XSearchResponse],
            error_mapper=search_x_stocks_error_mapper,
            request_options=request_options,
        )
