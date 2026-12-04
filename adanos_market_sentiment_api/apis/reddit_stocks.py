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
from ..errors.compare_stocks_error import CompareStocksErrorBody, compare_stocks_error_mapper
from ..errors.get_reddit_market_sentiment_error import (
    GetRedditMarketSentimentErrorBody,
    get_reddit_market_sentiment_error_mapper,
)
from ..errors.get_stats_error import GetStatsErrorBody, get_stats_error_mapper
from ..errors.get_stock_explanation_error import GetStockExplanationErrorBody, get_stock_explanation_error_mapper
from ..errors.get_stock_raw_mentions_error import GetStockRawMentionsErrorBody, get_stock_raw_mentions_error_mapper
from ..errors.get_stock_sentiment_error import GetStockSentimentErrorBody, get_stock_sentiment_error_mapper
from ..errors.get_trending_countries_error import GetTrendingCountriesErrorBody, get_trending_countries_error_mapper
from ..errors.get_trending_sectors_error import GetTrendingSectorsErrorBody, get_trending_sectors_error_mapper
from ..errors.get_trending_stocks_error import GetTrendingStocksErrorBody, get_trending_stocks_error_mapper
from ..errors.search_stocks_error import SearchStocksErrorBody, search_stocks_error_mapper
from ..models.compare_response import CompareResponse
from ..models.enums.type import TypeOrStr
from ..models.reddit_market_sentiment_response import RedditMarketSentimentResponse
from ..models.reddit_raw_mentions_response import RedditRawMentionsResponse
from ..models.reddit_stats_response import RedditStatsResponse
from ..models.search_response import SearchResponse
from ..models.stock_explanation_response import StockExplanationResponse
from ..models.stock_sentiment import StockSentiment
from ..models.trending_country import TrendingCountry
from ..models.trending_sector import TrendingSector
from ..models.trending_stock import TrendingStock
from ..server.server import Server


class RedditStocks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RedditStocksWithRawResponse(client, server, auth)

    def compare_stocks(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CompareResponse:
        """Compare up to 10 stock or ETF tickers side by side over the same UTC calendar-day period.

        Results are sorted by ``buzz_score`` descending and return the same core analytics used by ``/trending``:
        ``buzz_score``, ``trend``, ``trend_history``, ``mentions``, ``unique_posts``, ``subreddit_count``,
        ``sentiment_score``, ``bullish_pct``, ``bearish_pct`` and ``total_upvotes``. ``trend`` is activity momentum over
        the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement.
        For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

        Each requested ticker gets one row. Tickers without activity in the period, including unsupported ones, return
        zeroed metrics. Unsupported tickers have no company name; use ``/search`` to check support.

        ``mentions`` includes inherited thread-context mentions. Use raw ``/mentions`` without ``include_inherited`` for
        explicit-only rows.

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
                Response422ComparestocksCompareStocks | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.compare_stocks(tickers, from_=from_, to=to, request_options=request_options)
        )

    def get_reddit_market_sentiment(
        self, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> RedditMarketSentimentResponse:
        """Returns one reading for all Reddit stock discussion: overall buzz, sentiment split, activity trend, breadth
        and the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall Reddit stock activity with its own trailing 90-day baseline:
        - around ``50`` = normal Reddit market activity
        - higher = more active than usual
        - lower = quieter than usual

        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
        subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

        Use ``sentiment_score``, ``bullish_pct`` and ``bearish_pct`` for direction.

        ``mentions`` includes inherited thread-context mentions. Use raw ``/mentions`` without ``include_inherited`` for
        explicit-only rows.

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
                ``ErrorResponse | HistoricalLimitError | Response422GetredditmarketsentimentGetRedditMarketSentiment |
                RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_reddit_market_sentiment(from_=from_, to=to, request_options=request_options)
        )

    def get_stats(self, *, request_options: RequestOptionsOrDict | None = None) -> RedditStatsResponse:
        """Returns high-level Reddit stock dataset coverage metrics for questions like:
        - how many stock mention rows are stored
        - how many distinct tickers currently have Reddit data
        - how many mention rows and distinct tickers are present today (UTC)
        - how many supported tickers exist in the reference universe

        Today's counters start at 00:00 UTC and include post, comment and inherited thread-context mentions.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Rate limit exceeded Database temporarily unavailable Analytics request
                deadline exceeded ``error`` is ``ErrorResponse | RateLimitError | RawError``."""
        return unwrap(self._with_raw_response.get_stats(request_options=request_options))

    def get_stock_explanation(
        self, ticker: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> StockExplanationResponse:
        """Returns an AI-generated explanation for why a stock is trending on Reddit, based on recent mention data and
        sentiment. Explanations are cached for 6 hours.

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
                HistoricalLimitError | Response422GetstockexplanationGetStockExplanation | RateLimitError | Any |
                RawError``."""
        return unwrap(self._with_raw_response.get_stock_explanation(ticker, request_options=request_options))

    def get_stock_raw_mentions(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        include_inherited: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RedditRawMentionsResponse:
        """Returns raw mention rows for a specific stock ticker within the live raw-data retention window.
        **Professional account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - post/comment-level snippets
        - original timestamps
        - inherited-context filtering

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - ``include_inherited=false`` by default
        - empty result sets return ``200`` with ``results=[]``

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw mention rows to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            include_inherited: Include thread-context inherited mentions in addition to direct ticker mentions
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError | Response422GetstockrawmentionsGetStockRawMentions |
                RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_stock_raw_mentions(
                ticker,
                from_=from_,
                to=to,
                limit=limit,
                offset=offset,
                include_inherited=include_inherited,
                request_options=request_options,
            ),
        )

    def get_stock_sentiment(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StockSentiment:
        """Returns the Reddit report for one stock ticker.

        **Includes:**
        - ``buzz_score``: normalized Reddit activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``, ``positive_count``, ``negative_count``,
            ``neutral_count``: directional sentiment signals
        - ``mentions``, ``unique_posts``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
        - ``daily_trend``: daily Reddit activity and sentiment values
        - ``top_mentions``: top explicit Reddit mentions from the selected period, ranked by upvotes
        - ``top_subreddits``: top subreddit contributors by attributed mention count

        Use raw ``/mentions`` without ``include_inherited`` for explicit-only rows.

        Returns ``200`` with ``found: false`` when the ticker is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the ticker is unsupported.

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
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
                Response422GetstocksentimentGetStockSentiment | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_stock_sentiment(ticker, from_=from_, to=to, request_options=request_options)
        )

    def get_trending_countries(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[TrendingCountry]:
        """Returns the countries with the strongest aggregated Reddit stock discussion in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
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
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending countries
                found ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GettrendingcountriesGetTrendingCountries | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_trending_countries(
                from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def get_trending_sectors(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[TrendingSector]:
        """Returns the sectors with the strongest aggregated Reddit stock discussion in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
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
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending sectors
                found ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GettrendingsectorsGetTrendingSectors | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_trending_sectors(
                from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def get_trending_stocks(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[TrendingStock]:
        """Returns the Reddit stocks with the strongest discussion activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_posts``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value
            describes today so far and can differ from the selected-period ``buzz_score``; missing days are ``0.0``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            type_: Filter by asset type. Omit or use 'all' for all assets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending stocks found
                ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GettrendingstocksGetTrendingStocks | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_trending_stocks(
                from_=from_, to=to, limit=limit, offset=offset, type_=type_, request_options=request_options
            ),
        )

    def search_stocks(
        self, q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None
    ) -> SearchResponse:
        """Search stocks by ticker, company name or alias. Results prioritize match relevance first (exact ticker
        matches, then prefixes, then name/alias matches) and include a compact summary block for the last 7 UTC calendar
        days. Summary mentions include inherited thread-context mentions; use raw /mentions without include_inherited
        for explicit-only rows.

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
                Response422SearchstocksSearchStocks | RateLimitError | RawError``."""
        return unwrap(self._with_raw_response.search_stocks(q, limit=limit, request_options=request_options))

    @property
    def with_raw_response(self) -> RedditStocksWithRawResponse:
        return self._with_raw_response


class AsyncRedditStocks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRedditStocksWithRawResponse(client, server, auth)

    async def compare_stocks(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CompareResponse:
        """Compare up to 10 stock or ETF tickers side by side over the same UTC calendar-day period.

        Results are sorted by ``buzz_score`` descending and return the same core analytics used by ``/trending``:
        ``buzz_score``, ``trend``, ``trend_history``, ``mentions``, ``unique_posts``, ``subreddit_count``,
        ``sentiment_score``, ``bullish_pct``, ``bearish_pct`` and ``total_upvotes``. ``trend`` is activity momentum over
        the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement.
        For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

        Each requested ticker gets one row. Tickers without activity in the period, including unsupported ones, return
        zeroed metrics. Unsupported tickers have no company name; use ``/search`` to check support.

        ``mentions`` includes inherited thread-context mentions. Use raw ``/mentions`` without ``include_inherited`` for
        explicit-only rows.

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
                Response422ComparestocksCompareStocks | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.compare_stocks(tickers, from_=from_, to=to, request_options=request_options)
        )

    async def get_reddit_market_sentiment(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RedditMarketSentimentResponse:
        """Returns one reading for all Reddit stock discussion: overall buzz, sentiment split, activity trend, breadth
        and the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall Reddit stock activity with its own trailing 90-day baseline:
        - around ``50`` = normal Reddit market activity
        - higher = more active than usual
        - lower = quieter than usual

        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
        subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

        Use ``sentiment_score``, ``bullish_pct`` and ``bearish_pct`` for direction.

        ``mentions`` includes inherited thread-context mentions. Use raw ``/mentions`` without ``include_inherited`` for
        explicit-only rows.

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
                ``ErrorResponse | HistoricalLimitError | Response422GetredditmarketsentimentGetRedditMarketSentiment |
                RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_reddit_market_sentiment(
                from_=from_, to=to, request_options=request_options
            ),
        )

    async def get_stats(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> RedditStatsResponse:
        """Returns high-level Reddit stock dataset coverage metrics for questions like:
        - how many stock mention rows are stored
        - how many distinct tickers currently have Reddit data
        - how many mention rows and distinct tickers are present today (UTC)
        - how many supported tickers exist in the reference universe

        Today's counters start at 00:00 UTC and include post, comment and inherited thread-context mentions.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Rate limit exceeded Database temporarily unavailable Analytics request
                deadline exceeded ``error`` is ``ErrorResponse | RateLimitError | RawError``."""
        return unwrap(await self._with_raw_response.get_stats(request_options=request_options))

    async def get_stock_explanation(
        self, ticker: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StockExplanationResponse:
        """Returns an AI-generated explanation for why a stock is trending on Reddit, based on recent mention data and
        sentiment. Explanations are cached for 6 hours.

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
                HistoricalLimitError | Response422GetstockexplanationGetStockExplanation | RateLimitError | Any |
                RawError``."""
        return unwrap(await self._with_raw_response.get_stock_explanation(ticker, request_options=request_options))

    async def get_stock_raw_mentions(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        include_inherited: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RedditRawMentionsResponse:
        """Returns raw mention rows for a specific stock ticker within the live raw-data retention window.
        **Professional account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - post/comment-level snippets
        - original timestamps
        - inherited-context filtering

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - ``include_inherited=false`` by default
        - empty result sets return ``200`` with ``results=[]``

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw mention rows to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            include_inherited: Include thread-context inherited mentions in addition to direct ticker mentions
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError | Response422GetstockrawmentionsGetStockRawMentions |
                RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_stock_raw_mentions(
                ticker,
                from_=from_,
                to=to,
                limit=limit,
                offset=offset,
                include_inherited=include_inherited,
                request_options=request_options,
            ),
        )

    async def get_stock_sentiment(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StockSentiment:
        """Returns the Reddit report for one stock ticker.

        **Includes:**
        - ``buzz_score``: normalized Reddit activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``, ``positive_count``, ``negative_count``,
            ``neutral_count``: directional sentiment signals
        - ``mentions``, ``unique_posts``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
        - ``daily_trend``: daily Reddit activity and sentiment values
        - ``top_mentions``: top explicit Reddit mentions from the selected period, ranked by upvotes
        - ``top_subreddits``: top subreddit contributors by attributed mention count

        Use raw ``/mentions`` without ``include_inherited`` for explicit-only rows.

        Returns ``200`` with ``found: false`` when the ticker is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the ticker is unsupported.

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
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
                Response422GetstocksentimentGetStockSentiment | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_stock_sentiment(
                ticker, from_=from_, to=to, request_options=request_options
            ),
        )

    async def get_trending_countries(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[TrendingCountry]:
        """Returns the countries with the strongest aggregated Reddit stock discussion in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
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
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending countries
                found ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GettrendingcountriesGetTrendingCountries | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_trending_countries(
                from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def get_trending_sectors(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[TrendingSector]:
        """Returns the sectors with the strongest aggregated Reddit stock discussion in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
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
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending sectors
                found ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GettrendingsectorsGetTrendingSectors | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_trending_sectors(
                from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def get_trending_stocks(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[TrendingStock]:
        """Returns the Reddit stocks with the strongest discussion activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_posts``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value
            describes today so far and can differ from the selected-period ``buzz_score``; missing days are ``0.0``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            type_: Filter by asset type. Omit or use 'all' for all assets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending stocks found
                ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GettrendingstocksGetTrendingStocks | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_trending_stocks(
                from_=from_, to=to, limit=limit, offset=offset, type_=type_, request_options=request_options
            ),
        )

    async def search_stocks(
        self, q: str, *, limit: int | None = 20, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SearchResponse:
        """Search stocks by ticker, company name or alias. Results prioritize match relevance first (exact ticker
        matches, then prefixes, then name/alias matches) and include a compact summary block for the last 7 UTC calendar
        days. Summary mentions include inherited thread-context mentions; use raw /mentions without include_inherited
        for explicit-only rows.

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
                Response422SearchstocksSearchStocks | RateLimitError | RawError``."""
        return unwrap(await self._with_raw_response.search_stocks(q, limit=limit, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRedditStocksWithRawResponse:
        return self._with_raw_response


class RedditStocksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def compare_stocks(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CompareResponse, CompareStocksErrorBody]:
        """Compare up to 10 stock or ETF tickers side by side over the same UTC calendar-day period.

        Results are sorted by ``buzz_score`` descending and return the same core analytics used by ``/trending``:
        ``buzz_score``, ``trend``, ``trend_history``, ``mentions``, ``unique_posts``, ``subreddit_count``,
        ``sentiment_score``, ``bullish_pct``, ``bearish_pct`` and ``total_upvotes``. ``trend`` is activity momentum over
        the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement.
        For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

        Each requested ticker gets one row. Tickers without activity in the period, including unsupported ones, return
        zeroed metrics. Unsupported tickers have no company name; use ``/search`` to check support.

        ``mentions`` includes inherited thread-context mentions. Use raw ``/mentions`` without ``include_inherited`` for
        explicit-only rows.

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
                "/reddit/stocks/v1/compare"
            ),
            query_params=[
                param[str]("tickers", tickers),
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[CompareResponse],
            error_mapper=compare_stocks_error_mapper,
            request_options=request_options,
        )

    def get_reddit_market_sentiment(
        self, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RedditMarketSentimentResponse, GetRedditMarketSentimentErrorBody]:
        """Returns one reading for all Reddit stock discussion: overall buzz, sentiment split, activity trend, breadth
        and the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall Reddit stock activity with its own trailing 90-day baseline:
        - around ``50`` = normal Reddit market activity
        - higher = more active than usual
        - lower = quieter than usual

        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
        subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

        Use ``sentiment_score``, ``bullish_pct`` and ``bearish_pct`` for direction.

        ``mentions`` includes inherited thread-context mentions. Use raw ``/mentions`` without ``include_inherited`` for
        explicit-only rows.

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
                "/reddit/stocks/v1/market-sentiment"
            ),
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[RedditMarketSentimentResponse],
            error_mapper=get_reddit_market_sentiment_error_mapper,
            request_options=request_options,
        )

    def get_stats(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RedditStatsResponse, GetStatsErrorBody]:
        """Returns high-level Reddit stock dataset coverage metrics for questions like:
        - how many stock mention rows are stored
        - how many distinct tickers currently have Reddit data
        - how many mention rows and distinct tickers are present today (UTC)
        - how many supported tickers exist in the reference universe

        Today's counters start at 00:00 UTC and include post, comment and inherited thread-context mentions.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/stocks/v1/stats"
            ),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[RedditStatsResponse],
            error_mapper=get_stats_error_mapper,
            request_options=request_options,
        )

    def get_stock_explanation(
        self, ticker: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StockExplanationResponse, GetStockExplanationErrorBody]:
        """Returns an AI-generated explanation for why a stock is trending on Reddit, based on recent mention data and
        sentiment. Explanations are cached for 6 hours.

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
                "/reddit/stocks/v1/stock/{ticker}/explain"
            ),
            path_params=[param[str]("ticker", ticker)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[StockExplanationResponse],
            error_mapper=get_stock_explanation_error_mapper,
            request_options=request_options,
        )

    def get_stock_raw_mentions(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        include_inherited: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RedditRawMentionsResponse, GetStockRawMentionsErrorBody]:
        """Returns raw mention rows for a specific stock ticker within the live raw-data retention window.
        **Professional account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - post/comment-level snippets
        - original timestamps
        - inherited-context filtering

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - ``include_inherited=false`` by default
        - empty result sets return ``200`` with ``results=[]``

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw mention rows to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            include_inherited: Include thread-context inherited mentions in addition to direct ticker mentions
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/stocks/v1/stock/{ticker}/mentions"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[bool | None]("include_inherited", include_inherited),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[RedditRawMentionsResponse],
            error_mapper=get_stock_raw_mentions_error_mapper,
            request_options=request_options,
        )

    def get_stock_sentiment(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StockSentiment, GetStockSentimentErrorBody]:
        """Returns the Reddit report for one stock ticker.

        **Includes:**
        - ``buzz_score``: normalized Reddit activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``, ``positive_count``, ``negative_count``,
            ``neutral_count``: directional sentiment signals
        - ``mentions``, ``unique_posts``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
        - ``daily_trend``: daily Reddit activity and sentiment values
        - ``top_mentions``: top explicit Reddit mentions from the selected period, ranked by upvotes
        - ``top_subreddits``: top subreddit contributors by attributed mention count

        Use raw ``/mentions`` without ``include_inherited`` for explicit-only rows.

        Returns ``200`` with ``found: false`` when the ticker is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the ticker is unsupported.

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/stocks/v1/stock/{ticker}"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[StockSentiment],
            error_mapper=get_stock_sentiment_error_mapper,
            request_options=request_options,
        )

    def get_trending_countries(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[TrendingCountry], GetTrendingCountriesErrorBody]:
        """Returns the countries with the strongest aggregated Reddit stock discussion in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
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
                "/reddit/stocks/v1/trending/countries"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[list[TrendingCountry]],
            error_mapper=get_trending_countries_error_mapper,
            request_options=request_options,
        )

    def get_trending_sectors(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[TrendingSector], GetTrendingSectorsErrorBody]:
        """Returns the sectors with the strongest aggregated Reddit stock discussion in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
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
                "/reddit/stocks/v1/trending/sectors"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[list[TrendingSector]],
            error_mapper=get_trending_sectors_error_mapper,
            request_options=request_options,
        )

    def get_trending_stocks(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[TrendingStock], GetTrendingStocksErrorBody]:
        """Returns the Reddit stocks with the strongest discussion activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_posts``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value
            describes today so far and can differ from the selected-period ``buzz_score``; missing days are ``0.0``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            type_: Filter by asset type. Omit or use 'all' for all assets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/stocks/v1/trending"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[TypeOrStr | None]("type", type_),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[list[TrendingStock]],
            error_mapper=get_trending_stocks_error_mapper,
            request_options=request_options,
        )

    def search_stocks(
        self, q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SearchResponse, SearchStocksErrorBody]:
        """Search stocks by ticker, company name or alias. Results prioritize match relevance first (exact ticker
        matches, then prefixes, then name/alias matches) and include a compact summary block for the last 7 UTC calendar
        days. Summary mentions include inherited thread-context mentions; use raw /mentions without include_inherited
        for explicit-only rows.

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
                "/reddit/stocks/v1/search"
            ),
            query_params=[param[str]("q", q), param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[SearchResponse],
            error_mapper=search_stocks_error_mapper,
            request_options=request_options,
        )


class AsyncRedditStocksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def compare_stocks(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CompareResponse, CompareStocksErrorBody]:
        """Compare up to 10 stock or ETF tickers side by side over the same UTC calendar-day period.

        Results are sorted by ``buzz_score`` descending and return the same core analytics used by ``/trending``:
        ``buzz_score``, ``trend``, ``trend_history``, ``mentions``, ``unique_posts``, ``subreddit_count``,
        ``sentiment_score``, ``bullish_pct``, ``bearish_pct`` and ``total_upvotes``. ``trend`` is activity momentum over
        the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement.
        For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

        Each requested ticker gets one row. Tickers without activity in the period, including unsupported ones, return
        zeroed metrics. Unsupported tickers have no company name; use ``/search`` to check support.

        ``mentions`` includes inherited thread-context mentions. Use raw ``/mentions`` without ``include_inherited`` for
        explicit-only rows.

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
                "/reddit/stocks/v1/compare"
            ),
            query_params=[
                param[str]("tickers", tickers),
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[CompareResponse],
            error_mapper=compare_stocks_error_mapper,
            request_options=request_options,
        )

    async def get_reddit_market_sentiment(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RedditMarketSentimentResponse, GetRedditMarketSentimentErrorBody]:
        """Returns one reading for all Reddit stock discussion: overall buzz, sentiment split, activity trend, breadth
        and the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall Reddit stock activity with its own trailing 90-day baseline:
        - around ``50`` = normal Reddit market activity
        - higher = more active than usual
        - lower = quieter than usual

        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
        subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

        Use ``sentiment_score``, ``bullish_pct`` and ``bearish_pct`` for direction.

        ``mentions`` includes inherited thread-context mentions. Use raw ``/mentions`` without ``include_inherited`` for
        explicit-only rows.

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
                "/reddit/stocks/v1/market-sentiment"
            ),
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[RedditMarketSentimentResponse],
            error_mapper=get_reddit_market_sentiment_error_mapper,
            request_options=request_options,
        )

    async def get_stats(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RedditStatsResponse, GetStatsErrorBody]:
        """Returns high-level Reddit stock dataset coverage metrics for questions like:
        - how many stock mention rows are stored
        - how many distinct tickers currently have Reddit data
        - how many mention rows and distinct tickers are present today (UTC)
        - how many supported tickers exist in the reference universe

        Today's counters start at 00:00 UTC and include post, comment and inherited thread-context mentions.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/stocks/v1/stats"
            ),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[RedditStatsResponse],
            error_mapper=get_stats_error_mapper,
            request_options=request_options,
        )

    async def get_stock_explanation(
        self, ticker: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StockExplanationResponse, GetStockExplanationErrorBody]:
        """Returns an AI-generated explanation for why a stock is trending on Reddit, based on recent mention data and
        sentiment. Explanations are cached for 6 hours.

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
                "/reddit/stocks/v1/stock/{ticker}/explain"
            ),
            path_params=[param[str]("ticker", ticker)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[StockExplanationResponse],
            error_mapper=get_stock_explanation_error_mapper,
            request_options=request_options,
        )

    async def get_stock_raw_mentions(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        include_inherited: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RedditRawMentionsResponse, GetStockRawMentionsErrorBody]:
        """Returns raw mention rows for a specific stock ticker within the live raw-data retention window.
        **Professional account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - post/comment-level snippets
        - original timestamps
        - inherited-context filtering

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - ``include_inherited=false`` by default
        - empty result sets return ``200`` with ``results=[]``

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw mention rows to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            include_inherited: Include thread-context inherited mentions in addition to direct ticker mentions
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/stocks/v1/stock/{ticker}/mentions"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[bool | None]("include_inherited", include_inherited),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[RedditRawMentionsResponse],
            error_mapper=get_stock_raw_mentions_error_mapper,
            request_options=request_options,
        )

    async def get_stock_sentiment(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StockSentiment, GetStockSentimentErrorBody]:
        """Returns the Reddit report for one stock ticker.

        **Includes:**
        - ``buzz_score``: normalized Reddit activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``, ``positive_count``, ``negative_count``,
            ``neutral_count``: directional sentiment signals
        - ``mentions``, ``unique_posts``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
        - ``daily_trend``: daily Reddit activity and sentiment values
        - ``top_mentions``: top explicit Reddit mentions from the selected period, ranked by upvotes
        - ``top_subreddits``: top subreddit contributors by attributed mention count

        Use raw ``/mentions`` without ``include_inherited`` for explicit-only rows.

        Returns ``200`` with ``found: false`` when the ticker is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the ticker is unsupported.

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/stocks/v1/stock/{ticker}"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[StockSentiment],
            error_mapper=get_stock_sentiment_error_mapper,
            request_options=request_options,
        )

    async def get_trending_countries(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[TrendingCountry], GetTrendingCountriesErrorBody]:
        """Returns the countries with the strongest aggregated Reddit stock discussion in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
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
                "/reddit/stocks/v1/trending/countries"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[list[TrendingCountry]],
            error_mapper=get_trending_countries_error_mapper,
            request_options=request_options,
        )

    async def get_trending_sectors(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[TrendingSector], GetTrendingSectorsErrorBody]:
        """Returns the sectors with the strongest aggregated Reddit stock discussion in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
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
                "/reddit/stocks/v1/trending/sectors"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[list[TrendingSector]],
            error_mapper=get_trending_sectors_error_mapper,
            request_options=request_options,
        )

    async def get_trending_stocks(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[TrendingStock], GetTrendingStocksErrorBody]:
        """Returns the Reddit stocks with the strongest discussion activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_posts``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value
            describes today so far and can differ from the selected-period ``buzz_score``; missing days are ``0.0``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            type_: Filter by asset type. Omit or use 'all' for all assets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/stocks/v1/trending"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[TypeOrStr | None]("type", type_),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[list[TrendingStock]],
            error_mapper=get_trending_stocks_error_mapper,
            request_options=request_options,
        )

    async def search_stocks(
        self, q: str, *, limit: int | None = 20, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SearchResponse, SearchStocksErrorBody]:
        """Search stocks by ticker, company name or alias. Results prioritize match relevance first (exact ticker
        matches, then prefixes, then name/alias matches) and include a compact summary block for the last 7 UTC calendar
        days. Summary mentions include inherited thread-context mentions; use raw /mentions without include_inherited
        for explicit-only rows.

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
                "/reddit/stocks/v1/search"
            ),
            query_params=[param[str]("q", q), param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[SearchResponse],
            error_mapper=search_stocks_error_mapper,
            request_options=request_options,
        )
