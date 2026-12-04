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
from ..errors.compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api_error import (
    CompareNewsStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody,
    compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
)
from ..errors.compare_news_stocks_error import CompareNewsStocksErrorBody, compare_news_stocks_error_mapper
from ..errors.get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api_error import (
    GetNewsMarketSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody,
    get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
)
from ..errors.get_news_market_sentiment_error import (
    GetNewsMarketSentimentErrorBody,
    get_news_market_sentiment_error_mapper,
)
from ..errors.get_news_stats_error import GetNewsStatsErrorBody, get_news_stats_error_mapper
from ..errors.get_news_stock_explanation1_error import (
    GetNewsStockExplanation1ErrorBody,
    get_news_stock_explanation1_error_mapper,
)
from ..errors.get_news_stock_explanation_error import (
    GetNewsStockExplanationErrorBody,
    get_news_stock_explanation_error_mapper,
)
from ..errors.get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api_error import (
    GetNewsStockMentionsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody,
    get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
)
from ..errors.get_news_stock_mentions_error import GetNewsStockMentionsErrorBody, get_news_stock_mentions_error_mapper
from ..errors.get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api_error import (
    GetNewsStockSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody,
    get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
)
from ..errors.get_news_stock_sentiment_error import (
    GetNewsStockSentimentErrorBody,
    get_news_stock_sentiment_error_mapper,
)
from ..errors.get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api_error import (
    GetNewsTrendingCountriesAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody,
    get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
)
from ..errors.get_news_trending_countries_error import (
    GetNewsTrendingCountriesErrorBody,
    get_news_trending_countries_error_mapper,
)
from ..errors.get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api_error import (
    GetNewsTrendingSectorsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody,
    get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
)
from ..errors.get_news_trending_sectors_error import (
    GetNewsTrendingSectorsErrorBody,
    get_news_trending_sectors_error_mapper,
)
from ..errors.get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api_error import (
    GetNewsTrendingStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody,
    get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
)
from ..errors.get_news_trending_stocks_error import (
    GetNewsTrendingStocksErrorBody,
    get_news_trending_stocks_error_mapper,
)
from ..errors.search_news_stocks1_error import SearchNewsStocks1ErrorBody, search_news_stocks1_error_mapper
from ..errors.search_news_stocks_error import SearchNewsStocksErrorBody, search_news_stocks_error_mapper
from ..models.enums.type import TypeOrStr
from ..models.enums.type_get_news_trending_stocks import TypeGetNewsTrendingStocksOrStr
from ..models.news_compare_response import NewsCompareResponse
from ..models.news_market_sentiment_response import NewsMarketSentimentResponse
from ..models.news_raw_mentions_response import NewsRawMentionsResponse
from ..models.news_search_response import NewsSearchResponse
from ..models.news_stats_response import NewsStatsResponse
from ..models.news_stock_sentiment import NewsStockSentiment
from ..models.news_trending_country import NewsTrendingCountry
from ..models.news_trending_sector import NewsTrendingSector
from ..models.news_trending_stock import NewsTrendingStock
from ..models.stock_explanation_response import StockExplanationResponse
from ..server.server import Server


class NewsStocks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NewsStocksWithRawResponse(client, server, auth)

    def compare_news_stocks(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> NewsCompareResponse:
        """Compare up to 10 companies side by side using news coverage.

        Use it for watchlists: one compact row per ticker. Results are sorted by ``buzz_score`` descending and include
        ``trend``, ``trend_history``, ``source_count``, ``sentiment_score``, ``bullish_pct`` and ``bearish_pct``.
        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
        source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today). Each
        requested ticker gets one row. Tickers without activity in the period, including unsupported ones, return zeroed
        metrics. Unsupported tickers have no company name; use ``/search`` to check support.

        Args:
            tickers: Comma-separated News tickers. News company key: 1-32 ASCII letters/digits with an optional
                documented venue suffix, case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B,
                BRK-B), hyphens, ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only
                if assigned to that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one
                time series; ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR,
                .CA, .CL, .CN, .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L,
                .LS, .MC, .MI, .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS,
                .ST, .SW, .SZ, .T, .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA. Unknown keys, ambiguous keys and known
                companies without activity return zero-activity entries; Compare does not distinguish these states.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters News identity lookup or database service unavailable; no Legacy fallback is used Analytics
                request deadline exceeded Invalid compare item list ``error`` is ``CompareLimitError | ErrorResponse |
                HistoricalLimitError | Response422ComparenewsstocksCompareNewsStocks | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.compare_news_stocks(tickers, from_=from_, to=to, request_options=request_options)
        )

    def compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> NewsCompareResponse:
        """Compare multiple stock tickers side by side using the news sentiment dataset and buzz model.

        Use it when you already know the tickers and want a compact ranked table instead of full detail reports. Results
        are sorted by ``buzz_score`` descending and include ``trend``, ``trend_history``, ``source_count``,
        ``sentiment_score``, ``bullish_pct`` and ``bearish_pct``. ``trend`` is activity momentum over the current 3 UTC
        days vs previous 3 UTC days using mentions/articles and source breadth; not price movement. For ``from``/``to``,
        anchors at ``to`` (or now when ``to`` is today).

        Args:
            tickers: Comma-separated list of ticker symbols (e.g., TSLA,NVDA,AMD)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded Invalid compare item
                list ``error`` is ``CompareLimitError | ErrorResponse | HistoricalLimitError |
                Response422ComparenewsstocksCompareNewsStocks | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(
                tickers, from_=from_, to=to, days=days, request_options=request_options
            ),
        )

    def get_news_market_sentiment(
        self, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> NewsMarketSentimentResponse:
        """Returns one reading for all stock news coverage: overall buzz, sentiment split, activity trend, breadth and
        the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall stock news flow with its own trailing 90-day baseline:
        - around ``50`` = normal news activity
        - higher = broader coverage than usual
        - lower = quieter than usual

        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
        source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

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
                ``ErrorResponse | HistoricalLimitError | Response422GetnewsmarketsentimentGetNewsMarketSentiment |
                RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_news_market_sentiment(from_=from_, to=to, request_options=request_options)
        )

    def get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> NewsMarketSentimentResponse:
        """Returns the service-level News market sentiment snapshot across all tracked stocks when you want a single
        News-wide market state instead of per-ticker rankings. It includes service-wide buzz, sentiment split, activity
        trend, breadth metrics and the top drivers by current ``buzz_score``.

        ``buzz_score`` here means relative News market heat, not pure bullishness. It measures how hot overall stock
        news flow is versus News' own trailing 90-day baseline:
        - around ``50`` = normal news activity
        - higher = broader coverage than usual
        - lower = quieter than usual

        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
        source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

        Use ``sentiment_score``, ``bullish_pct`` and ``bearish_pct`` for direction.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError | Response422GetnewsmarketsentimentGetNewsMarketSentiment |
                RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(
                from_=from_, to=to, days=days, request_options=request_options
            ),
        )

    def get_news_stats(self, *, request_options: RequestOptionsOrDict | None = None) -> NewsStatsResponse:
        """Returns high-level coverage statistics for the news stocks dataset.

        Includes:
        - total mention rows stored
        - distinct tickers with news data
        - today's UTC mention and distinct ticker counts
        - total supported tickers in the reference universe

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Rate limit exceeded Database temporarily unavailable Analytics request
                deadline exceeded Unsupported source filter query parameter ``error`` is ``ErrorResponse |
                HttpValidationError | RateLimitError | RawError``."""
        return unwrap(self._with_raw_response.get_news_stats(request_options=request_options))

    def get_news_stock_explanation(
        self, ticker: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> StockExplanationResponse:
        """Returns an AI-generated explanation for why a stock is trending in the news dataset, anchored to article
        evidence.

        **Includes:**
        - ``explanation``: 1-2 sentence summary of why the stock is trending
        - ``cached``: whether this was served from cache
        - ``generated_at``: when the explanation was generated
        - ``model``: the language model that wrote the explanation

        Args:
            ticker: News company key: 1-32 ASCII letters/digits with an optional documented venue suffix,
                case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B, BRK-B), hyphens,
                ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only if assigned to
                that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one time series;
                ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR, .CA, .CL, .CN,
                .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L, .LS, .MC, .MI,
                .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS, .ST, .SW, .SZ, .T,
                .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Explanation or database service unavailable Analytics request deadline exceeded Resource not
                found or no data available for the requested asset/window ``error`` is ``ErrorResponse |
                HistoricalLimitError | Response422GetnewsstockexplanationGetNewsStockExplanation | RateLimitError | Any
                | RawError``."""
        return unwrap(self._with_raw_response.get_news_stock_explanation(ticker, request_options=request_options))

    def get_news_stock_explanation1(
        self, ticker: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> StockExplanationResponse:
        """Returns an AI-generated explanation for why a stock is trending in the news dataset, anchored to article
        evidence.

        **Includes:**
        - ``explanation``: 1-2 sentence summary of why the stock is trending
        - ``cached``: whether this was served from cache
        - ``generated_at``: when the explanation was generated
        - ``model``: which LLM model generated the explanation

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
                HistoricalLimitError | Response422GetnewsstockexplanationGetNewsStockExplanation | RateLimitError | Any
                | RawError``."""
        return unwrap(self._with_raw_response.get_news_stock_explanation1(ticker, request_options=request_options))

    def get_news_stock_mentions(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> NewsRawMentionsResponse:
        """Returns raw news mention rows for a specific stock ticker within the live raw-data retention window.
        **Professional account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - article-level snippets
        - original timestamps
        - source attribution for raw rows

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - supported tickers with no rows return ``200`` with ``results=[]``
        - unsupported tickers return ``404``, regardless of the requested window or offset

        Args:
            ticker: News company key: 1-32 ASCII letters/digits with an optional documented venue suffix,
                case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B, BRK-B), hyphens,
                ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only if assigned to
                that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one time series;
                ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR, .CA, .CL, .CN,
                .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L, .LS, .MC, .MI,
                .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS, .ST, .SW, .SZ, .T,
                .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw mentions to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters News identity lookup or database service unavailable; no Legacy fallback is used Analytics
                request deadline exceeded Unsupported ticker ``error`` is ``ErrorResponse | HistoricalLimitError |
                UnsupportedAssetError | Response422GetnewsstockmentionsGetNewsStockMentions | RateLimitError |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_news_stock_mentions(
                ticker, from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> NewsRawMentionsResponse:
        """Returns raw news mention rows for a specific stock ticker within the live raw-data retention window.
        **Professional account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - article-level snippets
        - original timestamps
        - source attribution for raw rows

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - empty result sets return ``200`` with ``results=[]``

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of raw mentions to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError | Response422GetnewsstockmentionsGetNewsStockMentions |
                RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api(
                ticker, from_=from_, to=to, days=days, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def get_news_stock_sentiment(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> NewsStockSentiment:
        """Returns the news report for one stock ticker.

        **Includes:**
        - ``buzz_score``: normalized news activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``source_count``: coverage volume and source breadth signals
        - ``daily_trend``: daily news activity and sentiment values
        - ``top_mentions``: representative recent articles from the selected period, with source attribution
        - ``top_sources``: top source contributors by mention count

        Returns ``200`` with ``found: false`` when the ticker is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the ticker is unsupported.

        Args:
            ticker: News company key: 1-32 ASCII letters/digits with an optional documented venue suffix,
                case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B, BRK-B), hyphens,
                ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only if assigned to
                that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one time series;
                ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR, .CA, .CL, .CN,
                .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L, .LS, .MC, .MI,
                .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS, .ST, .SW, .SZ, .T,
                .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters News identity lookup or database service unavailable; no Legacy fallback is used Analytics
                request deadline exceeded Unsupported ticker ``error`` is ``ErrorResponse | HistoricalLimitError |
                UnsupportedAssetError | Response422GetnewsstocksentimentGetNewsStockSentiment | RateLimitError |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_news_stock_sentiment(
                ticker, from_=from_, to=to, request_options=request_options
            ),
        )

    def get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> NewsStockSentiment:
        """Return the detailed news sentiment report for one stock ticker.

        **Includes:**
        - ``buzz_score``: normalized news activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``source_count``: coverage volume and source breadth signals
        - ``daily_trend``: daily news activity and sentiment values
        - ``top_mentions``: representative recent articles from the selected period, with source attribution
        - ``top_sources``: top source contributors by mention count

        Returns ``200`` with ``found: false`` when the ticker is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the ticker is unsupported.

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded Unsupported ticker
                ``error`` is ``ErrorResponse | HistoricalLimitError | UnsupportedAssetError |
                Response422GetnewsstocksentimentGetNewsStockSentiment | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(
                ticker, from_=from_, to=to, days=days, request_options=request_options
            ),
        )

    def get_news_trending_countries(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        source: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[NewsTrendingCountry]:
        """Returns the countries with the strongest aggregated news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``source_count``: coverage volume and breadth signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the country result

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending countries
                found ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GetnewstrendingcountriesGetNewsTrendingCountries | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_news_trending_countries(
                from_=from_, to=to, limit=limit, offset=offset, source=source, request_options=request_options
            ),
        )

    def get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        source: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[NewsTrendingCountry]:
        """Returns the countries with the strongest aggregated news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``source_count``: coverage volume and breadth signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the country result

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending countries
                found ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GetnewstrendingcountriesGetNewsTrendingCountries | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api(
                from_=from_,
                to=to,
                days=days,
                limit=limit,
                offset=offset,
                source=source,
                request_options=request_options,
            ),
        )

    def get_news_trending_sectors(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        source: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[NewsTrendingSector]:
        """Returns the sectors with the strongest aggregated news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``source_count``: coverage volume and breadth signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the sector result

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending sectors
                found ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GetnewstrendingsectorsGetNewsTrendingSectors | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_news_trending_sectors(
                from_=from_, to=to, limit=limit, offset=offset, source=source, request_options=request_options
            ),
        )

    def get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        source: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[NewsTrendingSector]:
        """Returns the sectors with the strongest aggregated news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``source_count``: coverage volume and breadth signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the sector result

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending sectors
                found ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GetnewstrendingsectorsGetNewsTrendingSectors | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api(
                from_=from_,
                to=to,
                days=days,
                limit=limit,
                offset=offset,
                source=source,
                request_options=request_options,
            ),
        )

    def get_news_trending_stocks(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeOrStr | None = None,
        source: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[NewsTrendingStock]:
        """Returns the stocks with the strongest news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``source_count``: coverage volume and source breadth signals
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value
            describes today so far and can differ from the selected-period ``buzz_score``; missing days are ``0.0``

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            type_: Filter by asset type. Omit or use 'all' for all assets.
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending stocks found
                ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GetnewstrendingstocksGetNewsTrendingStocks | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_news_trending_stocks(
                from_=from_,
                to=to,
                limit=limit,
                offset=offset,
                type_=type_,
                source=source,
                request_options=request_options,
            ),
        )

    def get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeGetNewsTrendingStocksOrStr | None = None,
        source: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[NewsTrendingStock]:
        """Returns the stocks with the strongest news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``source_count``: coverage volume and source breadth signals
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value
            describes today so far and can differ from the selected-period ``buzz_score``; missing days are ``0.0``

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            type_: Filter by asset type. Omit or use 'all' for all assets.
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending stocks found
                ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GetnewstrendingstocksGetNewsTrendingStocks | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(
                from_=from_,
                to=to,
                days=days,
                limit=limit,
                offset=offset,
                type_=type_,
                source=source,
                request_options=request_options,
            ),
        )

    def search_news_stocks(
        self, q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None
    ) -> NewsSearchResponse:
        """Search stocks by ticker, company name or alias in the News universe. Results prioritize exact ticker matches
        first, then prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC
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
                Response422SearchnewsstocksSearchNewsStocks | RateLimitError | RawError``."""
        return unwrap(self._with_raw_response.search_news_stocks(q, limit=limit, request_options=request_options))

    def search_news_stocks1(
        self, q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None
    ) -> NewsSearchResponse:
        """Search stocks by ticker, company name or alias in the News universe. Results prioritize exact ticker matches
        first, then prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC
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
                Response422SearchnewsstocksSearchNewsStocks | RateLimitError | RawError``."""
        return unwrap(self._with_raw_response.search_news_stocks1(q, limit=limit, request_options=request_options))

    @property
    def with_raw_response(self) -> NewsStocksWithRawResponse:
        return self._with_raw_response


class AsyncNewsStocks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNewsStocksWithRawResponse(client, server, auth)

    async def compare_news_stocks(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> NewsCompareResponse:
        """Compare up to 10 companies side by side using news coverage.

        Use it for watchlists: one compact row per ticker. Results are sorted by ``buzz_score`` descending and include
        ``trend``, ``trend_history``, ``source_count``, ``sentiment_score``, ``bullish_pct`` and ``bearish_pct``.
        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
        source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today). Each
        requested ticker gets one row. Tickers without activity in the period, including unsupported ones, return zeroed
        metrics. Unsupported tickers have no company name; use ``/search`` to check support.

        Args:
            tickers: Comma-separated News tickers. News company key: 1-32 ASCII letters/digits with an optional
                documented venue suffix, case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B,
                BRK-B), hyphens, ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only
                if assigned to that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one
                time series; ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR,
                .CA, .CL, .CN, .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L,
                .LS, .MC, .MI, .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS,
                .ST, .SW, .SZ, .T, .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA. Unknown keys, ambiguous keys and known
                companies without activity return zero-activity entries; Compare does not distinguish these states.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters News identity lookup or database service unavailable; no Legacy fallback is used Analytics
                request deadline exceeded Invalid compare item list ``error`` is ``CompareLimitError | ErrorResponse |
                HistoricalLimitError | Response422ComparenewsstocksCompareNewsStocks | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.compare_news_stocks(
                tickers, from_=from_, to=to, request_options=request_options
            ),
        )

    async def compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> NewsCompareResponse:
        """Compare multiple stock tickers side by side using the news sentiment dataset and buzz model.

        Use it when you already know the tickers and want a compact ranked table instead of full detail reports. Results
        are sorted by ``buzz_score`` descending and include ``trend``, ``trend_history``, ``source_count``,
        ``sentiment_score``, ``bullish_pct`` and ``bearish_pct``. ``trend`` is activity momentum over the current 3 UTC
        days vs previous 3 UTC days using mentions/articles and source breadth; not price movement. For ``from``/``to``,
        anchors at ``to`` (or now when ``to`` is today).

        Args:
            tickers: Comma-separated list of ticker symbols (e.g., TSLA,NVDA,AMD)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded Invalid compare item
                list ``error`` is ``CompareLimitError | ErrorResponse | HistoricalLimitError |
                Response422ComparenewsstocksCompareNewsStocks | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(
                tickers, from_=from_, to=to, days=days, request_options=request_options
            ),
        )

    async def get_news_market_sentiment(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> NewsMarketSentimentResponse:
        """Returns one reading for all stock news coverage: overall buzz, sentiment split, activity trend, breadth and
        the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall stock news flow with its own trailing 90-day baseline:
        - around ``50`` = normal news activity
        - higher = broader coverage than usual
        - lower = quieter than usual

        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
        source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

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
                ``ErrorResponse | HistoricalLimitError | Response422GetnewsmarketsentimentGetNewsMarketSentiment |
                RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_news_market_sentiment(from_=from_, to=to, request_options=request_options)
        )

    async def get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> NewsMarketSentimentResponse:
        """Returns the service-level News market sentiment snapshot across all tracked stocks when you want a single
        News-wide market state instead of per-ticker rankings. It includes service-wide buzz, sentiment split, activity
        trend, breadth metrics and the top drivers by current ``buzz_score``.

        ``buzz_score`` here means relative News market heat, not pure bullishness. It measures how hot overall stock
        news flow is versus News' own trailing 90-day baseline:
        - around ``50`` = normal news activity
        - higher = broader coverage than usual
        - lower = quieter than usual

        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
        source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

        Use ``sentiment_score``, ``bullish_pct`` and ``bearish_pct`` for direction.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError | Response422GetnewsmarketsentimentGetNewsMarketSentiment |
                RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(
                from_=from_, to=to, days=days, request_options=request_options
            ),
        )

    async def get_news_stats(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> NewsStatsResponse:
        """Returns high-level coverage statistics for the news stocks dataset.

        Includes:
        - total mention rows stored
        - distinct tickers with news data
        - today's UTC mention and distinct ticker counts
        - total supported tickers in the reference universe

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Rate limit exceeded Database temporarily unavailable Analytics request
                deadline exceeded Unsupported source filter query parameter ``error`` is ``ErrorResponse |
                HttpValidationError | RateLimitError | RawError``."""
        return unwrap(await self._with_raw_response.get_news_stats(request_options=request_options))

    async def get_news_stock_explanation(
        self, ticker: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StockExplanationResponse:
        """Returns an AI-generated explanation for why a stock is trending in the news dataset, anchored to article
        evidence.

        **Includes:**
        - ``explanation``: 1-2 sentence summary of why the stock is trending
        - ``cached``: whether this was served from cache
        - ``generated_at``: when the explanation was generated
        - ``model``: the language model that wrote the explanation

        Args:
            ticker: News company key: 1-32 ASCII letters/digits with an optional documented venue suffix,
                case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B, BRK-B), hyphens,
                ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only if assigned to
                that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one time series;
                ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR, .CA, .CL, .CN,
                .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L, .LS, .MC, .MI,
                .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS, .ST, .SW, .SZ, .T,
                .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Explanation or database service unavailable Analytics request deadline exceeded Resource not
                found or no data available for the requested asset/window ``error`` is ``ErrorResponse |
                HistoricalLimitError | Response422GetnewsstockexplanationGetNewsStockExplanation | RateLimitError | Any
                | RawError``."""
        return unwrap(await self._with_raw_response.get_news_stock_explanation(ticker, request_options=request_options))

    async def get_news_stock_explanation1(
        self, ticker: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StockExplanationResponse:
        """Returns an AI-generated explanation for why a stock is trending in the news dataset, anchored to article
        evidence.

        **Includes:**
        - ``explanation``: 1-2 sentence summary of why the stock is trending
        - ``cached``: whether this was served from cache
        - ``generated_at``: when the explanation was generated
        - ``model``: which LLM model generated the explanation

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
                HistoricalLimitError | Response422GetnewsstockexplanationGetNewsStockExplanation | RateLimitError | Any
                | RawError``."""
        return unwrap(
            await self._with_raw_response.get_news_stock_explanation1(ticker, request_options=request_options)
        )

    async def get_news_stock_mentions(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> NewsRawMentionsResponse:
        """Returns raw news mention rows for a specific stock ticker within the live raw-data retention window.
        **Professional account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - article-level snippets
        - original timestamps
        - source attribution for raw rows

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - supported tickers with no rows return ``200`` with ``results=[]``
        - unsupported tickers return ``404``, regardless of the requested window or offset

        Args:
            ticker: News company key: 1-32 ASCII letters/digits with an optional documented venue suffix,
                case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B, BRK-B), hyphens,
                ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only if assigned to
                that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one time series;
                ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR, .CA, .CL, .CN,
                .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L, .LS, .MC, .MI,
                .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS, .ST, .SW, .SZ, .T,
                .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw mentions to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters News identity lookup or database service unavailable; no Legacy fallback is used Analytics
                request deadline exceeded Unsupported ticker ``error`` is ``ErrorResponse | HistoricalLimitError |
                UnsupportedAssetError | Response422GetnewsstockmentionsGetNewsStockMentions | RateLimitError |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_news_stock_mentions(
                ticker, from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> NewsRawMentionsResponse:
        """Returns raw news mention rows for a specific stock ticker within the live raw-data retention window.
        **Professional account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - article-level snippets
        - original timestamps
        - source attribution for raw rows

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - empty result sets return ``200`` with ``results=[]``

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of raw mentions to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError | Response422GetnewsstockmentionsGetNewsStockMentions |
                RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api(
                ticker, from_=from_, to=to, days=days, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def get_news_stock_sentiment(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> NewsStockSentiment:
        """Returns the news report for one stock ticker.

        **Includes:**
        - ``buzz_score``: normalized news activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``source_count``: coverage volume and source breadth signals
        - ``daily_trend``: daily news activity and sentiment values
        - ``top_mentions``: representative recent articles from the selected period, with source attribution
        - ``top_sources``: top source contributors by mention count

        Returns ``200`` with ``found: false`` when the ticker is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the ticker is unsupported.

        Args:
            ticker: News company key: 1-32 ASCII letters/digits with an optional documented venue suffix,
                case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B, BRK-B), hyphens,
                ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only if assigned to
                that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one time series;
                ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR, .CA, .CL, .CN,
                .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L, .LS, .MC, .MI,
                .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS, .ST, .SW, .SZ, .T,
                .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters News identity lookup or database service unavailable; no Legacy fallback is used Analytics
                request deadline exceeded Unsupported ticker ``error`` is ``ErrorResponse | HistoricalLimitError |
                UnsupportedAssetError | Response422GetnewsstocksentimentGetNewsStockSentiment | RateLimitError |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_news_stock_sentiment(
                ticker, from_=from_, to=to, request_options=request_options
            ),
        )

    async def get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> NewsStockSentiment:
        """Return the detailed news sentiment report for one stock ticker.

        **Includes:**
        - ``buzz_score``: normalized news activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``source_count``: coverage volume and source breadth signals
        - ``daily_trend``: daily news activity and sentiment values
        - ``top_mentions``: representative recent articles from the selected period, with source attribution
        - ``top_sources``: top source contributors by mention count

        Returns ``200`` with ``found: false`` when the ticker is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the ticker is unsupported.

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded Unsupported ticker
                ``error`` is ``ErrorResponse | HistoricalLimitError | UnsupportedAssetError |
                Response422GetnewsstocksentimentGetNewsStockSentiment | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(
                ticker, from_=from_, to=to, days=days, request_options=request_options
            ),
        )

    async def get_news_trending_countries(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        source: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[NewsTrendingCountry]:
        """Returns the countries with the strongest aggregated news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``source_count``: coverage volume and breadth signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the country result

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending countries
                found ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GetnewstrendingcountriesGetNewsTrendingCountries | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_news_trending_countries(
                from_=from_, to=to, limit=limit, offset=offset, source=source, request_options=request_options
            ),
        )

    async def get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        source: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[NewsTrendingCountry]:
        """Returns the countries with the strongest aggregated news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``source_count``: coverage volume and breadth signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the country result

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending countries
                found ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GetnewstrendingcountriesGetNewsTrendingCountries | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api(
                from_=from_,
                to=to,
                days=days,
                limit=limit,
                offset=offset,
                source=source,
                request_options=request_options,
            ),
        )

    async def get_news_trending_sectors(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        source: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[NewsTrendingSector]:
        """Returns the sectors with the strongest aggregated news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``source_count``: coverage volume and breadth signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the sector result

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending sectors
                found ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GetnewstrendingsectorsGetNewsTrendingSectors | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_news_trending_sectors(
                from_=from_, to=to, limit=limit, offset=offset, source=source, request_options=request_options
            ),
        )

    async def get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        source: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[NewsTrendingSector]:
        """Returns the sectors with the strongest aggregated news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``source_count``: coverage volume and breadth signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the sector result

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending sectors
                found ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GetnewstrendingsectorsGetNewsTrendingSectors | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api(
                from_=from_,
                to=to,
                days=days,
                limit=limit,
                offset=offset,
                source=source,
                request_options=request_options,
            ),
        )

    async def get_news_trending_stocks(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeOrStr | None = None,
        source: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[NewsTrendingStock]:
        """Returns the stocks with the strongest news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``source_count``: coverage volume and source breadth signals
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value
            describes today so far and can differ from the selected-period ``buzz_score``; missing days are ``0.0``

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            type_: Filter by asset type. Omit or use 'all' for all assets.
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending stocks found
                ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GetnewstrendingstocksGetNewsTrendingStocks | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_news_trending_stocks(
                from_=from_,
                to=to,
                limit=limit,
                offset=offset,
                type_=type_,
                source=source,
                request_options=request_options,
            ),
        )

    async def get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeGetNewsTrendingStocksOrStr | None = None,
        source: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[NewsTrendingStock]:
        """Returns the stocks with the strongest news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``source_count``: coverage volume and source breadth signals
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value
            describes today so far and can differ from the selected-period ``buzz_score``; missing days are ``0.0``

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            type_: Filter by asset type. Omit or use 'all' for all assets.
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending stocks found
                ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GetnewstrendingstocksGetNewsTrendingStocks | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(
                from_=from_,
                to=to,
                days=days,
                limit=limit,
                offset=offset,
                type_=type_,
                source=source,
                request_options=request_options,
            ),
        )

    async def search_news_stocks(
        self, q: str, *, limit: int | None = 20, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> NewsSearchResponse:
        """Search stocks by ticker, company name or alias in the News universe. Results prioritize exact ticker matches
        first, then prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC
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
                Response422SearchnewsstocksSearchNewsStocks | RateLimitError | RawError``."""
        return unwrap(await self._with_raw_response.search_news_stocks(q, limit=limit, request_options=request_options))

    async def search_news_stocks1(
        self, q: str, *, limit: int | None = 20, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> NewsSearchResponse:
        """Search stocks by ticker, company name or alias in the News universe. Results prioritize exact ticker matches
        first, then prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC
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
                Response422SearchnewsstocksSearchNewsStocks | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.search_news_stocks1(q, limit=limit, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncNewsStocksWithRawResponse:
        return self._with_raw_response


class NewsStocksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def compare_news_stocks(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[NewsCompareResponse, CompareNewsStocksErrorBody]:
        """Compare up to 10 companies side by side using news coverage.

        Use it for watchlists: one compact row per ticker. Results are sorted by ``buzz_score`` descending and include
        ``trend``, ``trend_history``, ``source_count``, ``sentiment_score``, ``bullish_pct`` and ``bearish_pct``.
        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
        source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today). Each
        requested ticker gets one row. Tickers without activity in the period, including unsupported ones, return zeroed
        metrics. Unsupported tickers have no company name; use ``/search`` to check support.

        Args:
            tickers: Comma-separated News tickers. News company key: 1-32 ASCII letters/digits with an optional
                documented venue suffix, case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B,
                BRK-B), hyphens, ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only
                if assigned to that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one
                time series; ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR,
                .CA, .CL, .CN, .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L,
                .LS, .MC, .MI, .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS,
                .ST, .SW, .SZ, .T, .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA. Unknown keys, ambiguous keys and known
                companies without activity return zero-activity entries; Compare does not distinguish these states.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/news/stocks/v1/compare"
            ),
            query_params=[
                param[str]("tickers", tickers),
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[NewsCompareResponse],
            error_mapper=compare_news_stocks_error_mapper,
            request_options=request_options,
        )

    def compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[NewsCompareResponse, CompareNewsStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody]:
        """Compare multiple stock tickers side by side using the news sentiment dataset and buzz model.

        Use it when you already know the tickers and want a compact ranked table instead of full detail reports. Results
        are sorted by ``buzz_score`` descending and include ``trend``, ``trend_history``, ``source_count``,
        ``sentiment_score``, ``bullish_pct`` and ``bearish_pct``. ``trend`` is activity momentum over the current 3 UTC
        days vs previous 3 UTC days using mentions/articles and source breadth; not price movement. For ``from``/``to``,
        anchors at ``to`` (or now when ``to`` is today).

        Args:
            tickers: Comma-separated list of ticker symbols (e.g., TSLA,NVDA,AMD)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api("/compare"),
            query_params=[
                param[str]("tickers", tickers),
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[NewsCompareResponse],
            error_mapper=compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
            request_options=request_options,
        )

    def get_news_market_sentiment(
        self, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[NewsMarketSentimentResponse, GetNewsMarketSentimentErrorBody]:
        """Returns one reading for all stock news coverage: overall buzz, sentiment split, activity trend, breadth and
        the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall stock news flow with its own trailing 90-day baseline:
        - around ``50`` = normal news activity
        - higher = broader coverage than usual
        - lower = quieter than usual

        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
        source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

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
                "/news/stocks/v1/market-sentiment"
            ),
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[NewsMarketSentimentResponse],
            error_mapper=get_news_market_sentiment_error_mapper,
            request_options=request_options,
        )

    def get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        NewsMarketSentimentResponse, GetNewsMarketSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
    ]:
        """Returns the service-level News market sentiment snapshot across all tracked stocks when you want a single
        News-wide market state instead of per-ticker rankings. It includes service-wide buzz, sentiment split, activity
        trend, breadth metrics and the top drivers by current ``buzz_score``.

        ``buzz_score`` here means relative News market heat, not pure bullishness. It measures how hot overall stock
        news flow is versus News' own trailing 90-day baseline:
        - around ``50`` = normal news activity
        - higher = broader coverage than usual
        - lower = quieter than usual

        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
        source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

        Use ``sentiment_score``, ``bullish_pct`` and ``bearish_pct`` for direction.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/market-sentiment"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[NewsMarketSentimentResponse],
            error_mapper=get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
            request_options=request_options,
        )

    def get_news_stats(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[NewsStatsResponse, GetNewsStatsErrorBody]:
        """Returns high-level coverage statistics for the news stocks dataset.

        Includes:
        - total mention rows stored
        - distinct tickers with news data
        - today's UTC mention and distinct ticker counts
        - total supported tickers in the reference universe

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/news/stocks/v1/stats"
            ),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[NewsStatsResponse],
            error_mapper=get_news_stats_error_mapper,
            request_options=request_options,
        )

    def get_news_stock_explanation(
        self, ticker: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StockExplanationResponse, GetNewsStockExplanationErrorBody]:
        """Returns an AI-generated explanation for why a stock is trending in the news dataset, anchored to article
        evidence.

        **Includes:**
        - ``explanation``: 1-2 sentence summary of why the stock is trending
        - ``cached``: whether this was served from cache
        - ``generated_at``: when the explanation was generated
        - ``model``: the language model that wrote the explanation

        Args:
            ticker: News company key: 1-32 ASCII letters/digits with an optional documented venue suffix,
                case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B, BRK-B), hyphens,
                ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only if assigned to
                that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one time series;
                ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR, .CA, .CL, .CN,
                .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L, .LS, .MC, .MI,
                .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS, .ST, .SW, .SZ, .T,
                .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/news/stocks/v1/stock/{ticker}/explain"
            ),
            path_params=[param[str]("ticker", ticker)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[StockExplanationResponse],
            error_mapper=get_news_stock_explanation_error_mapper,
            request_options=request_options,
        )

    def get_news_stock_explanation1(
        self, ticker: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StockExplanationResponse, GetNewsStockExplanation1ErrorBody]:
        """Returns an AI-generated explanation for why a stock is trending in the news dataset, anchored to article
        evidence.

        **Includes:**
        - ``explanation``: 1-2 sentence summary of why the stock is trending
        - ``cached``: whether this was served from cache
        - ``generated_at``: when the explanation was generated
        - ``model``: which LLM model generated the explanation

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/stock/{ticker}/explain"
            ),
            path_params=[param[str]("ticker", ticker)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[StockExplanationResponse],
            error_mapper=get_news_stock_explanation1_error_mapper,
            request_options=request_options,
        )

    def get_news_stock_mentions(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[NewsRawMentionsResponse, GetNewsStockMentionsErrorBody]:
        """Returns raw news mention rows for a specific stock ticker within the live raw-data retention window.
        **Professional account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - article-level snippets
        - original timestamps
        - source attribution for raw rows

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - supported tickers with no rows return ``200`` with ``results=[]``
        - unsupported tickers return ``404``, regardless of the requested window or offset

        Args:
            ticker: News company key: 1-32 ASCII letters/digits with an optional documented venue suffix,
                case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B, BRK-B), hyphens,
                ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only if assigned to
                that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one time series;
                ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR, .CA, .CL, .CN,
                .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L, .LS, .MC, .MI,
                .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS, .ST, .SW, .SZ, .T,
                .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw mentions to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/news/stocks/v1/stock/{ticker}/mentions"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[NewsRawMentionsResponse],
            error_mapper=get_news_stock_mentions_error_mapper,
            request_options=request_options,
        )

    def get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        NewsRawMentionsResponse, GetNewsStockMentionsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
    ]:
        """Returns raw news mention rows for a specific stock ticker within the live raw-data retention window.
        **Professional account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - article-level snippets
        - original timestamps
        - source attribution for raw rows

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - empty result sets return ``200`` with ``results=[]``

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of raw mentions to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/stock/{ticker}/mentions"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[NewsRawMentionsResponse],
            error_mapper=get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
            request_options=request_options,
        )

    def get_news_stock_sentiment(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[NewsStockSentiment, GetNewsStockSentimentErrorBody]:
        """Returns the news report for one stock ticker.

        **Includes:**
        - ``buzz_score``: normalized news activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``source_count``: coverage volume and source breadth signals
        - ``daily_trend``: daily news activity and sentiment values
        - ``top_mentions``: representative recent articles from the selected period, with source attribution
        - ``top_sources``: top source contributors by mention count

        Returns ``200`` with ``found: false`` when the ticker is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the ticker is unsupported.

        Args:
            ticker: News company key: 1-32 ASCII letters/digits with an optional documented venue suffix,
                case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B, BRK-B), hyphens,
                ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only if assigned to
                that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one time series;
                ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR, .CA, .CL, .CN,
                .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L, .LS, .MC, .MI,
                .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS, .ST, .SW, .SZ, .T,
                .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/news/stocks/v1/stock/{ticker}"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[NewsStockSentiment],
            error_mapper=get_news_stock_sentiment_error_mapper,
            request_options=request_options,
        )

    def get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        NewsStockSentiment, GetNewsStockSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
    ]:
        """Return the detailed news sentiment report for one stock ticker.

        **Includes:**
        - ``buzz_score``: normalized news activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``source_count``: coverage volume and source breadth signals
        - ``daily_trend``: daily news activity and sentiment values
        - ``top_mentions``: representative recent articles from the selected period, with source attribution
        - ``top_sources``: top source contributors by mention count

        Returns ``200`` with ``found: false`` when the ticker is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the ticker is unsupported.

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/stock/{ticker}"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[NewsStockSentiment],
            error_mapper=get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
            request_options=request_options,
        )

    def get_news_trending_countries(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        source: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[NewsTrendingCountry], GetNewsTrendingCountriesErrorBody]:
        """Returns the countries with the strongest aggregated news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``source_count``: coverage volume and breadth signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the country result

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/news/stocks/v1/trending/countries"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[str | None]("source", source),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[list[NewsTrendingCountry]],
            error_mapper=get_news_trending_countries_error_mapper,
            request_options=request_options,
        )

    def get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        source: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[NewsTrendingCountry], GetNewsTrendingCountriesAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
    ]:
        """Returns the countries with the strongest aggregated news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``source_count``: coverage volume and breadth signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the country result

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/trending/countries"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[str | None]("source", source),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[list[NewsTrendingCountry]],
            error_mapper=get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
            request_options=request_options,
        )

    def get_news_trending_sectors(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        source: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[NewsTrendingSector], GetNewsTrendingSectorsErrorBody]:
        """Returns the sectors with the strongest aggregated news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``source_count``: coverage volume and breadth signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the sector result

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/news/stocks/v1/trending/sectors"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[str | None]("source", source),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[list[NewsTrendingSector]],
            error_mapper=get_news_trending_sectors_error_mapper,
            request_options=request_options,
        )

    def get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        source: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[NewsTrendingSector], GetNewsTrendingSectorsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
    ]:
        """Returns the sectors with the strongest aggregated news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``source_count``: coverage volume and breadth signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the sector result

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/trending/sectors"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[str | None]("source", source),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[list[NewsTrendingSector]],
            error_mapper=get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
            request_options=request_options,
        )

    def get_news_trending_stocks(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeOrStr | None = None,
        source: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[NewsTrendingStock], GetNewsTrendingStocksErrorBody]:
        """Returns the stocks with the strongest news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``source_count``: coverage volume and source breadth signals
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value
            describes today so far and can differ from the selected-period ``buzz_score``; missing days are ``0.0``

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            type_: Filter by asset type. Omit or use 'all' for all assets.
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/news/stocks/v1/trending"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[TypeOrStr | None]("type", type_),
                param[str | None]("source", source),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[list[NewsTrendingStock]],
            error_mapper=get_news_trending_stocks_error_mapper,
            request_options=request_options,
        )

    def get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeGetNewsTrendingStocksOrStr | None = None,
        source: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[NewsTrendingStock], GetNewsTrendingStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
    ]:
        """Returns the stocks with the strongest news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``source_count``: coverage volume and source breadth signals
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value
            describes today so far and can differ from the selected-period ``buzz_score``; missing days are ``0.0``

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            type_: Filter by asset type. Omit or use 'all' for all assets.
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api("/trending"),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[TypeGetNewsTrendingStocksOrStr | None]("type", type_),
                param[str | None]("source", source),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[list[NewsTrendingStock]],
            error_mapper=get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
            request_options=request_options,
        )

    def search_news_stocks(
        self, q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[NewsSearchResponse, SearchNewsStocksErrorBody]:
        """Search stocks by ticker, company name or alias in the News universe. Results prioritize exact ticker matches
        first, then prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC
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
                "/news/stocks/v1/search"
            ),
            query_params=[param[str]("q", q), param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[NewsSearchResponse],
            error_mapper=search_news_stocks_error_mapper,
            request_options=request_options,
        )

    def search_news_stocks1(
        self, q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[NewsSearchResponse, SearchNewsStocks1ErrorBody]:
        """Search stocks by ticker, company name or alias in the News universe. Results prioritize exact ticker matches
        first, then prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC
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
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api("/search"),
            query_params=[param[str]("q", q), param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[NewsSearchResponse],
            error_mapper=search_news_stocks1_error_mapper,
            request_options=request_options,
        )


class AsyncNewsStocksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def compare_news_stocks(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[NewsCompareResponse, CompareNewsStocksErrorBody]:
        """Compare up to 10 companies side by side using news coverage.

        Use it for watchlists: one compact row per ticker. Results are sorted by ``buzz_score`` descending and include
        ``trend``, ``trend_history``, ``source_count``, ``sentiment_score``, ``bullish_pct`` and ``bearish_pct``.
        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
        source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today). Each
        requested ticker gets one row. Tickers without activity in the period, including unsupported ones, return zeroed
        metrics. Unsupported tickers have no company name; use ``/search`` to check support.

        Args:
            tickers: Comma-separated News tickers. News company key: 1-32 ASCII letters/digits with an optional
                documented venue suffix, case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B,
                BRK-B), hyphens, ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only
                if assigned to that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one
                time series; ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR,
                .CA, .CL, .CN, .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L,
                .LS, .MC, .MI, .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS,
                .ST, .SW, .SZ, .T, .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA. Unknown keys, ambiguous keys and known
                companies without activity return zero-activity entries; Compare does not distinguish these states.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/news/stocks/v1/compare"
            ),
            query_params=[
                param[str]("tickers", tickers),
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[NewsCompareResponse],
            error_mapper=compare_news_stocks_error_mapper,
            request_options=request_options,
        )

    async def compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[NewsCompareResponse, CompareNewsStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody]:
        """Compare multiple stock tickers side by side using the news sentiment dataset and buzz model.

        Use it when you already know the tickers and want a compact ranked table instead of full detail reports. Results
        are sorted by ``buzz_score`` descending and include ``trend``, ``trend_history``, ``source_count``,
        ``sentiment_score``, ``bullish_pct`` and ``bearish_pct``. ``trend`` is activity momentum over the current 3 UTC
        days vs previous 3 UTC days using mentions/articles and source breadth; not price movement. For ``from``/``to``,
        anchors at ``to`` (or now when ``to`` is today).

        Args:
            tickers: Comma-separated list of ticker symbols (e.g., TSLA,NVDA,AMD)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api("/compare"),
            query_params=[
                param[str]("tickers", tickers),
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[NewsCompareResponse],
            error_mapper=compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
            request_options=request_options,
        )

    async def get_news_market_sentiment(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[NewsMarketSentimentResponse, GetNewsMarketSentimentErrorBody]:
        """Returns one reading for all stock news coverage: overall buzz, sentiment split, activity trend, breadth and
        the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall stock news flow with its own trailing 90-day baseline:
        - around ``50`` = normal news activity
        - higher = broader coverage than usual
        - lower = quieter than usual

        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
        source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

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
                "/news/stocks/v1/market-sentiment"
            ),
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[NewsMarketSentimentResponse],
            error_mapper=get_news_market_sentiment_error_mapper,
            request_options=request_options,
        )

    async def get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        NewsMarketSentimentResponse, GetNewsMarketSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
    ]:
        """Returns the service-level News market sentiment snapshot across all tracked stocks when you want a single
        News-wide market state instead of per-ticker rankings. It includes service-wide buzz, sentiment split, activity
        trend, breadth metrics and the top drivers by current ``buzz_score``.

        ``buzz_score`` here means relative News market heat, not pure bullishness. It measures how hot overall stock
        news flow is versus News' own trailing 90-day baseline:
        - around ``50`` = normal news activity
        - higher = broader coverage than usual
        - lower = quieter than usual

        ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
        source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

        Use ``sentiment_score``, ``bullish_pct`` and ``bearish_pct`` for direction.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/market-sentiment"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[NewsMarketSentimentResponse],
            error_mapper=get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
            request_options=request_options,
        )

    async def get_news_stats(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[NewsStatsResponse, GetNewsStatsErrorBody]:
        """Returns high-level coverage statistics for the news stocks dataset.

        Includes:
        - total mention rows stored
        - distinct tickers with news data
        - today's UTC mention and distinct ticker counts
        - total supported tickers in the reference universe

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/news/stocks/v1/stats"
            ),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[NewsStatsResponse],
            error_mapper=get_news_stats_error_mapper,
            request_options=request_options,
        )

    async def get_news_stock_explanation(
        self, ticker: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StockExplanationResponse, GetNewsStockExplanationErrorBody]:
        """Returns an AI-generated explanation for why a stock is trending in the news dataset, anchored to article
        evidence.

        **Includes:**
        - ``explanation``: 1-2 sentence summary of why the stock is trending
        - ``cached``: whether this was served from cache
        - ``generated_at``: when the explanation was generated
        - ``model``: the language model that wrote the explanation

        Args:
            ticker: News company key: 1-32 ASCII letters/digits with an optional documented venue suffix,
                case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B, BRK-B), hyphens,
                ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only if assigned to
                that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one time series;
                ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR, .CA, .CL, .CN,
                .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L, .LS, .MC, .MI,
                .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS, .ST, .SW, .SZ, .T,
                .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/news/stocks/v1/stock/{ticker}/explain"
            ),
            path_params=[param[str]("ticker", ticker)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[StockExplanationResponse],
            error_mapper=get_news_stock_explanation_error_mapper,
            request_options=request_options,
        )

    async def get_news_stock_explanation1(
        self, ticker: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StockExplanationResponse, GetNewsStockExplanation1ErrorBody]:
        """Returns an AI-generated explanation for why a stock is trending in the news dataset, anchored to article
        evidence.

        **Includes:**
        - ``explanation``: 1-2 sentence summary of why the stock is trending
        - ``cached``: whether this was served from cache
        - ``generated_at``: when the explanation was generated
        - ``model``: which LLM model generated the explanation

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/stock/{ticker}/explain"
            ),
            path_params=[param[str]("ticker", ticker)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[StockExplanationResponse],
            error_mapper=get_news_stock_explanation1_error_mapper,
            request_options=request_options,
        )

    async def get_news_stock_mentions(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[NewsRawMentionsResponse, GetNewsStockMentionsErrorBody]:
        """Returns raw news mention rows for a specific stock ticker within the live raw-data retention window.
        **Professional account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - article-level snippets
        - original timestamps
        - source attribution for raw rows

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - supported tickers with no rows return ``200`` with ``results=[]``
        - unsupported tickers return ``404``, regardless of the requested window or offset

        Args:
            ticker: News company key: 1-32 ASCII letters/digits with an optional documented venue suffix,
                case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B, BRK-B), hyphens,
                ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only if assigned to
                that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one time series;
                ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR, .CA, .CL, .CN,
                .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L, .LS, .MC, .MI,
                .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS, .ST, .SW, .SZ, .T,
                .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw mentions to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/news/stocks/v1/stock/{ticker}/mentions"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[NewsRawMentionsResponse],
            error_mapper=get_news_stock_mentions_error_mapper,
            request_options=request_options,
        )

    async def get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        NewsRawMentionsResponse, GetNewsStockMentionsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
    ]:
        """Returns raw news mention rows for a specific stock ticker within the live raw-data retention window.
        **Professional account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - article-level snippets
        - original timestamps
        - source attribution for raw rows

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - empty result sets return ``200`` with ``results=[]``

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of raw mentions to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/stock/{ticker}/mentions"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[NewsRawMentionsResponse],
            error_mapper=get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
            request_options=request_options,
        )

    async def get_news_stock_sentiment(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[NewsStockSentiment, GetNewsStockSentimentErrorBody]:
        """Returns the news report for one stock ticker.

        **Includes:**
        - ``buzz_score``: normalized news activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``source_count``: coverage volume and source breadth signals
        - ``daily_trend``: daily news activity and sentiment values
        - ``top_mentions``: representative recent articles from the selected period, with source attribution
        - ``top_sources``: top source contributors by mention count

        Returns ``200`` with ``found: false`` when the ticker is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the ticker is unsupported.

        Args:
            ticker: News company key: 1-32 ASCII letters/digits with an optional documented venue suffix,
                case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B, BRK-B), hyphens,
                ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only if assigned to
                that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one time series;
                ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR, .CA, .CL, .CN,
                .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L, .LS, .MC, .MI,
                .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS, .ST, .SW, .SZ, .T,
                .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/news/stocks/v1/stock/{ticker}"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[NewsStockSentiment],
            error_mapper=get_news_stock_sentiment_error_mapper,
            request_options=request_options,
        )

    async def get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        NewsStockSentiment, GetNewsStockSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
    ]:
        """Return the detailed news sentiment report for one stock ticker.

        **Includes:**
        - ``buzz_score``: normalized news activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``source_count``: coverage volume and source breadth signals
        - ``daily_trend``: daily news activity and sentiment values
        - ``top_mentions``: representative recent articles from the selected period, with source attribution
        - ``top_sources``: top source contributors by mention count

        Returns ``200`` with ``found: false`` when the ticker is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the ticker is unsupported.

        Args:
            ticker: Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/stock/{ticker}"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[NewsStockSentiment],
            error_mapper=get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
            request_options=request_options,
        )

    async def get_news_trending_countries(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        source: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[NewsTrendingCountry], GetNewsTrendingCountriesErrorBody]:
        """Returns the countries with the strongest aggregated news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``source_count``: coverage volume and breadth signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the country result

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/news/stocks/v1/trending/countries"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[str | None]("source", source),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[list[NewsTrendingCountry]],
            error_mapper=get_news_trending_countries_error_mapper,
            request_options=request_options,
        )

    async def get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        source: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[NewsTrendingCountry], GetNewsTrendingCountriesAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
    ]:
        """Returns the countries with the strongest aggregated news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``source_count``: coverage volume and breadth signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the country result

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/trending/countries"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[str | None]("source", source),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[list[NewsTrendingCountry]],
            error_mapper=get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
            request_options=request_options,
        )

    async def get_news_trending_sectors(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        source: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[NewsTrendingSector], GetNewsTrendingSectorsErrorBody]:
        """Returns the sectors with the strongest aggregated news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``source_count``: coverage volume and breadth signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the sector result

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/news/stocks/v1/trending/sectors"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[str | None]("source", source),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[list[NewsTrendingSector]],
            error_mapper=get_news_trending_sectors_error_mapper,
            request_options=request_options,
        )

    async def get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        source: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[NewsTrendingSector], GetNewsTrendingSectorsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
    ]:
        """Returns the sectors with the strongest aggregated news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``mentions``, ``unique_tickers``, ``source_count``: coverage volume and breadth signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``top_tickers``: up to 5 tickers driving the sector result

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/trending/sectors"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[str | None]("source", source),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[list[NewsTrendingSector]],
            error_mapper=get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
            request_options=request_options,
        )

    async def get_news_trending_stocks(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeOrStr | None = None,
        source: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[NewsTrendingStock], GetNewsTrendingStocksErrorBody]:
        """Returns the stocks with the strongest news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``source_count``: coverage volume and source breadth signals
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value
            describes today so far and can differ from the selected-period ``buzz_score``; missing days are ``0.0``

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            type_: Filter by asset type. Omit or use 'all' for all assets.
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/news/stocks/v1/trending"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[TypeOrStr | None]("type", type_),
                param[str | None]("source", source),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[list[NewsTrendingStock]],
            error_mapper=get_news_trending_stocks_error_mapper,
            request_options=request_options,
        )

    async def get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeGetNewsTrendingStocksOrStr | None = None,
        source: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[NewsTrendingStock], GetNewsTrendingStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
    ]:
        """Returns the stocks with the strongest news coverage activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and
            source breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``source_count``: coverage volume and source breadth signals
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value
            describes today so far and can differ from the selected-period ``buzz_score``; missing days are ``0.0``

        Use ``source`` only when you want the ranking filtered to one publisher or source family.

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of results
            offset: Number of items to skip for pagination
            type_: Filter by asset type. Omit or use 'all' for all assets.
            source: Optional source filter (strict canonical source id or known alias)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api("/trending"),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[TypeGetNewsTrendingStocksOrStr | None]("type", type_),
                param[str | None]("source", source),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[list[NewsTrendingStock]],
            error_mapper=get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api_error_mapper,
            request_options=request_options,
        )

    async def search_news_stocks(
        self, q: str, *, limit: int | None = 20, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[NewsSearchResponse, SearchNewsStocksErrorBody]:
        """Search stocks by ticker, company name or alias in the News universe. Results prioritize exact ticker matches
        first, then prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC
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
                "/news/stocks/v1/search"
            ),
            query_params=[param[str]("q", q), param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[NewsSearchResponse],
            error_mapper=search_news_stocks_error_mapper,
            request_options=request_options,
        )

    async def search_news_stocks1(
        self, q: str, *, limit: int | None = 20, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[NewsSearchResponse, SearchNewsStocks1ErrorBody]:
        """Search stocks by ticker, company name or alias in the News universe. Results prioritize exact ticker matches
        first, then prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC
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
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api("/search"),
            query_params=[param[str]("q", q), param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[NewsSearchResponse],
            error_mapper=search_news_stocks1_error_mapper,
            request_options=request_options,
        )
