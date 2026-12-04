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
from ..errors.compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api_error import (
    CompareRedditCryptoTokensAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody,
    compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api_error_mapper,
)
from ..errors.compare_reddit_crypto_tokens_error import (
    CompareRedditCryptoTokensErrorBody,
    compare_reddit_crypto_tokens_error_mapper,
)
from ..errors.get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api_error import (
    GetRedditCryptoMarketSentimentAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody,
    get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api_error_mapper,
)
from ..errors.get_reddit_crypto_market_sentiment_error import (
    GetRedditCryptoMarketSentimentErrorBody,
    get_reddit_crypto_market_sentiment_error_mapper,
)
from ..errors.get_reddit_crypto_stats_error import GetRedditCryptoStatsErrorBody, get_reddit_crypto_stats_error_mapper
from ..errors.get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api_error import (
    GetRedditCryptoTokenAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody,
    get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api_error_mapper,
)
from ..errors.get_reddit_crypto_token_error import GetRedditCryptoTokenErrorBody, get_reddit_crypto_token_error_mapper
from ..errors.get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api_error import (
    GetRedditCryptoTokenMentionsAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody,
    get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api_error_mapper,
)
from ..errors.get_reddit_crypto_token_mentions_error import (
    GetRedditCryptoTokenMentionsErrorBody,
    get_reddit_crypto_token_mentions_error_mapper,
)
from ..errors.get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api_error import (
    GetRedditCryptoTrendingAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody,
    get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api_error_mapper,
)
from ..errors.get_reddit_crypto_trending_error import (
    GetRedditCryptoTrendingErrorBody,
    get_reddit_crypto_trending_error_mapper,
)
from ..errors.search_reddit_crypto1_error import SearchRedditCrypto1ErrorBody, search_reddit_crypto1_error_mapper
from ..errors.search_reddit_crypto_error import SearchRedditCryptoErrorBody, search_reddit_crypto_error_mapper
from ..models.crypto_compare_response import CryptoCompareResponse
from ..models.crypto_market_sentiment_response import CryptoMarketSentimentResponse
from ..models.crypto_raw_mentions_response import CryptoRawMentionsResponse
from ..models.crypto_search_response import CryptoSearchResponse
from ..models.crypto_stats_response import CryptoStatsResponse
from ..models.crypto_token_sentiment import CryptoTokenSentiment
from ..models.crypto_trending_token import CryptoTrendingToken
from ..server.server import Server


class RedditCrypto:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RedditCryptoWithRawResponse(client, server, auth)

    def compare_reddit_crypto_tokens(
        self,
        symbols: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CryptoCompareResponse:
        """Compare up to 10 crypto symbols side by side over the same UTC calendar-day period.

        Use it for watchlists: one compact row per symbol. Results are sorted by ``buzz_score`` descending and include
        attributed ``mentions``, ``trend``, ``trend_history``, ``unique_posts``, ``subreddit_count``,
        ``sentiment_score``, ``bullish_pct``, ``bearish_pct`` and ``total_upvotes``. ``trend`` is activity momentum over
        the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement.
        For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today). Each requested symbol gets one row.
        Symbols without activity in the period, including unsupported ones, return zeroed metrics. Unsupported symbols
        have no name; use ``/search`` to check support.

        Args:
            symbols: Comma-separated symbols (e.g., BTC,ETH,SOL)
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
                Response422CompareredditcryptotokensCompareRedditCryptoTokens | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.compare_reddit_crypto_tokens(
                symbols, from_=from_, to=to, request_options=request_options
            ),
        )

    def compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        symbols: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CryptoCompareResponse:
        """Compare up to 10 crypto symbols side by side over the same UTC calendar-day period.

        Use it when you already know the symbols and want a compact ranked table instead of full detail reports. Results
        are sorted by ``buzz_score`` descending and include attributed ``mentions``, ``trend``, ``trend_history``,
        ``unique_posts``, ``subreddit_count``, ``sentiment_score``, ``bullish_pct``, ``bearish_pct`` and
        ``total_upvotes``. ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using
        mentions, upvotes and subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when
        ``to`` is today).

        Args:
            symbols: Comma-separated symbols (e.g., BTC,ETH,SOL)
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
                Response422CompareredditcryptotokensCompareRedditCryptoTokens | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api(
                symbols, from_=from_, to=to, days=days, request_options=request_options
            ),
        )

    def get_reddit_crypto_market_sentiment(
        self, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> CryptoMarketSentimentResponse:
        """Returns one reading for all Reddit crypto discussion: overall buzz, sentiment split, activity trend, breadth
        and the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall Reddit crypto discussion with its own trailing 90-day baseline:
        - around ``50`` = normal Reddit crypto activity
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
                ``ErrorResponse | HistoricalLimitError |
                Response422GetredditcryptomarketsentimentGetRedditCryptoMarketSentiment | RateLimitError |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_reddit_crypto_market_sentiment(
                from_=from_, to=to, request_options=request_options
            ),
        )

    def get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CryptoMarketSentimentResponse:
        """Returns the service-level Reddit Crypto market sentiment snapshot across all tracked assets when you want a
        single Reddit-Crypto-wide market state instead of per-asset rankings. It includes service-wide buzz, sentiment
        split, activity trend, breadth metrics and the top drivers by current ``buzz_score``.

        ``buzz_score`` here means relative Reddit Crypto market heat, not pure bullishness. It measures how hot overall
        Reddit crypto discussion is versus Reddit Crypto's own trailing 90-day baseline:
        - around ``50`` = normal Reddit crypto activity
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
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError |
                Response422GetredditcryptomarketsentimentGetRedditCryptoMarketSentiment | RateLimitError |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api(
                from_=from_, to=to, days=days, request_options=request_options
            ),
        )

    def get_reddit_crypto_stats(self, *, request_options: RequestOptionsOrDict | None = None) -> CryptoStatsResponse:
        """Returns high-level Reddit Crypto dataset coverage metrics.

        Includes:
        - total mention rows stored
        - number of distinct tracked symbols with data, exposed as ``unique_tokens``
        - today's UTC mention and distinct symbol counts, exposed as ``unique_tokens_today``
        - number of supported symbols, exposed as ``supported_tokens``

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Rate limit exceeded Database temporarily unavailable Analytics request
                deadline exceeded ``error`` is ``ErrorResponse | RateLimitError | RawError``."""
        return unwrap(self._with_raw_response.get_reddit_crypto_stats(request_options=request_options))

    def get_reddit_crypto_token(
        self,
        symbol: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CryptoTokenSentiment:
        """Returns the Reddit report for one crypto symbol.

        **Includes:**
        - ``buzz_score``: normalized Reddit activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_posts``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
        - ``daily_trend``: daily Reddit activity and sentiment values
        - ``top_mentions``: representative high-engagement Reddit posts or comments from the selected period

        Returns ``200`` with ``found: false`` when the symbol is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the symbol is unsupported.

        Args:
            symbol: Crypto symbol (e.g., BTC, $ETH, SOL)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded Unsupported crypto
                symbol ``error`` is ``ErrorResponse | HistoricalLimitError | UnsupportedAssetError |
                Response422GetredditcryptotokenGetRedditCryptoToken | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_reddit_crypto_token(symbol, from_=from_, to=to, request_options=request_options)
        )

    def get_reddit_crypto_token_mentions(
        self,
        symbol: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        include_inherited: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CryptoRawMentionsResponse:
        """Returns raw Reddit mention rows for a specific crypto symbol within the live raw-data retention window.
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
            symbol: Crypto symbol (e.g., BTC, $ETH, SOL)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw mentions to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            include_inherited: Include inherited thread-context mentions in addition to direct symbol matches
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError |
                Response422GetredditcryptotokenmentionsGetRedditCryptoTokenMentions | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_reddit_crypto_token_mentions(
                symbol,
                from_=from_,
                to=to,
                limit=limit,
                offset=offset,
                include_inherited=include_inherited,
                request_options=request_options,
            ),
        )

    def get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        symbol: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        include_inherited: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CryptoRawMentionsResponse:
        """Returns raw Reddit mention rows for a specific crypto symbol within the live raw-data retention window.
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
            symbol: Crypto symbol (e.g., BTC, $ETH, SOL)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of raw mentions to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            include_inherited: Include inherited thread-context mentions in addition to direct symbol matches
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError |
                Response422GetredditcryptotokenmentionsGetRedditCryptoTokenMentions | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api(
                symbol,
                from_=from_,
                to=to,
                days=days,
                limit=limit,
                offset=offset,
                include_inherited=include_inherited,
                request_options=request_options,
            ),
        )

    def get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        symbol: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CryptoTokenSentiment:
        """Returns the detailed Reddit report for one crypto symbol.

        **Includes:**
        - ``buzz_score``: normalized Reddit activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_posts``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
        - ``daily_trend``: daily Reddit activity and sentiment values
        - ``top_mentions``: representative high-engagement Reddit posts or comments from the selected period

        Returns ``200`` with ``found: false`` when the symbol is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the symbol is unsupported.

        Args:
            symbol: Crypto symbol (e.g., BTC, $ETH, SOL)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded Unsupported crypto
                symbol ``error`` is ``ErrorResponse | HistoricalLimitError | UnsupportedAssetError |
                Response422GetredditcryptotokenGetRedditCryptoToken | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api(
                symbol, from_=from_, to=to, days=days, request_options=request_options
            ),
        )

    def get_reddit_crypto_trending(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[CryptoTrendingToken]:
        """Returns the crypto assets with the strongest Reddit discussion activity in the selected period, ranked by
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
            limit: Maximum tokens to return
            offset: Pagination offset
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending crypto
                tokens found ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GetredditcryptotrendingGetRedditCryptoTrending | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_reddit_crypto_trending(
                from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[CryptoTrendingToken]:
        """Returns the crypto assets with the strongest Reddit discussion activity in the selected period, ranked by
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
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum tokens to return
            offset: Pagination offset
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending crypto
                tokens found ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GetredditcryptotrendingGetRedditCryptoTrending | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api(
                from_=from_, to=to, days=days, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def search_reddit_crypto(
        self, q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None
    ) -> CryptoSearchResponse:
        """Search known crypto assets by symbol, name or alias. Results prioritize exact symbol matches first, then
        prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC calendar days.
        Summary ``mentions`` includes inherited thread-context mentions.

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
                Response422SearchredditcryptoSearchRedditCrypto | RateLimitError | RawError``."""
        return unwrap(self._with_raw_response.search_reddit_crypto(q, limit=limit, request_options=request_options))

    def search_reddit_crypto1(
        self, q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None
    ) -> CryptoSearchResponse:
        """Search known crypto assets by symbol, name or alias. Results prioritize exact symbol matches first, then
        prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC calendar days.
        Summary ``mentions`` includes inherited thread-context mentions.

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
                Response422SearchredditcryptoSearchRedditCrypto | RateLimitError | RawError``."""
        return unwrap(self._with_raw_response.search_reddit_crypto1(q, limit=limit, request_options=request_options))

    @property
    def with_raw_response(self) -> RedditCryptoWithRawResponse:
        return self._with_raw_response


class AsyncRedditCrypto:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRedditCryptoWithRawResponse(client, server, auth)

    async def compare_reddit_crypto_tokens(
        self,
        symbols: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CryptoCompareResponse:
        """Compare up to 10 crypto symbols side by side over the same UTC calendar-day period.

        Use it for watchlists: one compact row per symbol. Results are sorted by ``buzz_score`` descending and include
        attributed ``mentions``, ``trend``, ``trend_history``, ``unique_posts``, ``subreddit_count``,
        ``sentiment_score``, ``bullish_pct``, ``bearish_pct`` and ``total_upvotes``. ``trend`` is activity momentum over
        the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement.
        For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today). Each requested symbol gets one row.
        Symbols without activity in the period, including unsupported ones, return zeroed metrics. Unsupported symbols
        have no name; use ``/search`` to check support.

        Args:
            symbols: Comma-separated symbols (e.g., BTC,ETH,SOL)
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
                Response422CompareredditcryptotokensCompareRedditCryptoTokens | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.compare_reddit_crypto_tokens(
                symbols, from_=from_, to=to, request_options=request_options
            ),
        )

    async def compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        symbols: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CryptoCompareResponse:
        """Compare up to 10 crypto symbols side by side over the same UTC calendar-day period.

        Use it when you already know the symbols and want a compact ranked table instead of full detail reports. Results
        are sorted by ``buzz_score`` descending and include attributed ``mentions``, ``trend``, ``trend_history``,
        ``unique_posts``, ``subreddit_count``, ``sentiment_score``, ``bullish_pct``, ``bearish_pct`` and
        ``total_upvotes``. ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using
        mentions, upvotes and subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when
        ``to`` is today).

        Args:
            symbols: Comma-separated symbols (e.g., BTC,ETH,SOL)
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
                Response422CompareredditcryptotokensCompareRedditCryptoTokens | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api(
                symbols, from_=from_, to=to, days=days, request_options=request_options
            ),
        )

    async def get_reddit_crypto_market_sentiment(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CryptoMarketSentimentResponse:
        """Returns one reading for all Reddit crypto discussion: overall buzz, sentiment split, activity trend, breadth
        and the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall Reddit crypto discussion with its own trailing 90-day baseline:
        - around ``50`` = normal Reddit crypto activity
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
                ``ErrorResponse | HistoricalLimitError |
                Response422GetredditcryptomarketsentimentGetRedditCryptoMarketSentiment | RateLimitError |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_reddit_crypto_market_sentiment(
                from_=from_, to=to, request_options=request_options
            ),
        )

    async def get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CryptoMarketSentimentResponse:
        """Returns the service-level Reddit Crypto market sentiment snapshot across all tracked assets when you want a
        single Reddit-Crypto-wide market state instead of per-asset rankings. It includes service-wide buzz, sentiment
        split, activity trend, breadth metrics and the top drivers by current ``buzz_score``.

        ``buzz_score`` here means relative Reddit Crypto market heat, not pure bullishness. It measures how hot overall
        Reddit crypto discussion is versus Reddit Crypto's own trailing 90-day baseline:
        - around ``50`` = normal Reddit crypto activity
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
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError |
                Response422GetredditcryptomarketsentimentGetRedditCryptoMarketSentiment | RateLimitError |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api(
                from_=from_, to=to, days=days, request_options=request_options
            ),
        )

    async def get_reddit_crypto_stats(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CryptoStatsResponse:
        """Returns high-level Reddit Crypto dataset coverage metrics.

        Includes:
        - total mention rows stored
        - number of distinct tracked symbols with data, exposed as ``unique_tokens``
        - today's UTC mention and distinct symbol counts, exposed as ``unique_tokens_today``
        - number of supported symbols, exposed as ``supported_tokens``

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Rate limit exceeded Database temporarily unavailable Analytics request
                deadline exceeded ``error`` is ``ErrorResponse | RateLimitError | RawError``."""
        return unwrap(await self._with_raw_response.get_reddit_crypto_stats(request_options=request_options))

    async def get_reddit_crypto_token(
        self,
        symbol: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CryptoTokenSentiment:
        """Returns the Reddit report for one crypto symbol.

        **Includes:**
        - ``buzz_score``: normalized Reddit activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_posts``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
        - ``daily_trend``: daily Reddit activity and sentiment values
        - ``top_mentions``: representative high-engagement Reddit posts or comments from the selected period

        Returns ``200`` with ``found: false`` when the symbol is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the symbol is unsupported.

        Args:
            symbol: Crypto symbol (e.g., BTC, $ETH, SOL)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded Unsupported crypto
                symbol ``error`` is ``ErrorResponse | HistoricalLimitError | UnsupportedAssetError |
                Response422GetredditcryptotokenGetRedditCryptoToken | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_reddit_crypto_token(
                symbol, from_=from_, to=to, request_options=request_options
            ),
        )

    async def get_reddit_crypto_token_mentions(
        self,
        symbol: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        include_inherited: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CryptoRawMentionsResponse:
        """Returns raw Reddit mention rows for a specific crypto symbol within the live raw-data retention window.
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
            symbol: Crypto symbol (e.g., BTC, $ETH, SOL)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw mentions to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            include_inherited: Include inherited thread-context mentions in addition to direct symbol matches
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError |
                Response422GetredditcryptotokenmentionsGetRedditCryptoTokenMentions | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_reddit_crypto_token_mentions(
                symbol,
                from_=from_,
                to=to,
                limit=limit,
                offset=offset,
                include_inherited=include_inherited,
                request_options=request_options,
            ),
        )

    async def get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        symbol: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        include_inherited: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CryptoRawMentionsResponse:
        """Returns raw Reddit mention rows for a specific crypto symbol within the live raw-data retention window.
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
            symbol: Crypto symbol (e.g., BTC, $ETH, SOL)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of raw mentions to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            include_inherited: Include inherited thread-context mentions in addition to direct symbol matches
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError |
                Response422GetredditcryptotokenmentionsGetRedditCryptoTokenMentions | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api(
                symbol,
                from_=from_,
                to=to,
                days=days,
                limit=limit,
                offset=offset,
                include_inherited=include_inherited,
                request_options=request_options,
            ),
        )

    async def get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        symbol: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CryptoTokenSentiment:
        """Returns the detailed Reddit report for one crypto symbol.

        **Includes:**
        - ``buzz_score``: normalized Reddit activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_posts``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
        - ``daily_trend``: daily Reddit activity and sentiment values
        - ``top_mentions``: representative high-engagement Reddit posts or comments from the selected period

        Returns ``200`` with ``found: false`` when the symbol is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the symbol is unsupported.

        Args:
            symbol: Crypto symbol (e.g., BTC, $ETH, SOL)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded Unsupported crypto
                symbol ``error`` is ``ErrorResponse | HistoricalLimitError | UnsupportedAssetError |
                Response422GetredditcryptotokenGetRedditCryptoToken | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api(
                symbol, from_=from_, to=to, days=days, request_options=request_options
            ),
        )

    async def get_reddit_crypto_trending(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[CryptoTrendingToken]:
        """Returns the crypto assets with the strongest Reddit discussion activity in the selected period, ranked by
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
            limit: Maximum tokens to return
            offset: Pagination offset
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending crypto
                tokens found ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GetredditcryptotrendingGetRedditCryptoTrending | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_reddit_crypto_trending(
                from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[CryptoTrendingToken]:
        """Returns the crypto assets with the strongest Reddit discussion activity in the selected period, ranked by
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
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum tokens to return
            offset: Pagination offset
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded No trending crypto
                tokens found ``error`` is ``ErrorResponse | HistoricalLimitError | Any |
                Response422GetredditcryptotrendingGetRedditCryptoTrending | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api(
                from_=from_, to=to, days=days, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def search_reddit_crypto(
        self, q: str, *, limit: int | None = 20, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CryptoSearchResponse:
        """Search known crypto assets by symbol, name or alias. Results prioritize exact symbol matches first, then
        prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC calendar days.
        Summary ``mentions`` includes inherited thread-context mentions.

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
                Response422SearchredditcryptoSearchRedditCrypto | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.search_reddit_crypto(q, limit=limit, request_options=request_options)
        )

    async def search_reddit_crypto1(
        self, q: str, *, limit: int | None = 20, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CryptoSearchResponse:
        """Search known crypto assets by symbol, name or alias. Results prioritize exact symbol matches first, then
        prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC calendar days.
        Summary ``mentions`` includes inherited thread-context mentions.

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
                Response422SearchredditcryptoSearchRedditCrypto | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.search_reddit_crypto1(q, limit=limit, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncRedditCryptoWithRawResponse:
        return self._with_raw_response


class RedditCryptoWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def compare_reddit_crypto_tokens(
        self,
        symbols: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CryptoCompareResponse, CompareRedditCryptoTokensErrorBody]:
        """Compare up to 10 crypto symbols side by side over the same UTC calendar-day period.

        Use it for watchlists: one compact row per symbol. Results are sorted by ``buzz_score`` descending and include
        attributed ``mentions``, ``trend``, ``trend_history``, ``unique_posts``, ``subreddit_count``,
        ``sentiment_score``, ``bullish_pct``, ``bearish_pct`` and ``total_upvotes``. ``trend`` is activity momentum over
        the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement.
        For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today). Each requested symbol gets one row.
        Symbols without activity in the period, including unsupported ones, return zeroed metrics. Unsupported symbols
        have no name; use ``/search`` to check support.

        Args:
            symbols: Comma-separated symbols (e.g., BTC,ETH,SOL)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/crypto/v1/compare"
            ),
            query_params=[
                param[str]("symbols", symbols),
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[CryptoCompareResponse],
            error_mapper=compare_reddit_crypto_tokens_error_mapper,
            request_options=request_options,
        )

    def compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        symbols: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        CryptoCompareResponse, CompareRedditCryptoTokensAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
    ]:
        """Compare up to 10 crypto symbols side by side over the same UTC calendar-day period.

        Use it when you already know the symbols and want a compact ranked table instead of full detail reports. Results
        are sorted by ``buzz_score`` descending and include attributed ``mentions``, ``trend``, ``trend_history``,
        ``unique_posts``, ``subreddit_count``, ``sentiment_score``, ``bullish_pct``, ``bearish_pct`` and
        ``total_upvotes``. ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using
        mentions, upvotes and subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when
        ``to`` is today).

        Args:
            symbols: Comma-separated symbols (e.g., BTC,ETH,SOL)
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
                param[str]("symbols", symbols),
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[CryptoCompareResponse],
            error_mapper=compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api_error_mapper,
            request_options=request_options,
        )

    def get_reddit_crypto_market_sentiment(
        self, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CryptoMarketSentimentResponse, GetRedditCryptoMarketSentimentErrorBody]:
        """Returns one reading for all Reddit crypto discussion: overall buzz, sentiment split, activity trend, breadth
        and the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall Reddit crypto discussion with its own trailing 90-day baseline:
        - around ``50`` = normal Reddit crypto activity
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
                "/reddit/crypto/v1/market-sentiment"
            ),
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[CryptoMarketSentimentResponse],
            error_mapper=get_reddit_crypto_market_sentiment_error_mapper,
            request_options=request_options,
        )

    def get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        CryptoMarketSentimentResponse,
        GetRedditCryptoMarketSentimentAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody,
    ]:
        """Returns the service-level Reddit Crypto market sentiment snapshot across all tracked assets when you want a
        single Reddit-Crypto-wide market state instead of per-asset rankings. It includes service-wide buzz, sentiment
        split, activity trend, breadth metrics and the top drivers by current ``buzz_score``.

        ``buzz_score`` here means relative Reddit Crypto market heat, not pure bullishness. It measures how hot overall
        Reddit crypto discussion is versus Reddit Crypto's own trailing 90-day baseline:
        - around ``50`` = normal Reddit crypto activity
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
            decoder=json_decoder[CryptoMarketSentimentResponse],
            error_mapper=get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api_error_mapper,
            request_options=request_options,
        )

    def get_reddit_crypto_stats(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CryptoStatsResponse, GetRedditCryptoStatsErrorBody]:
        """Returns high-level Reddit Crypto dataset coverage metrics.

        Includes:
        - total mention rows stored
        - number of distinct tracked symbols with data, exposed as ``unique_tokens``
        - today's UTC mention and distinct symbol counts, exposed as ``unique_tokens_today``
        - number of supported symbols, exposed as ``supported_tokens``

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/crypto/v1/stats"
            ),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[CryptoStatsResponse],
            error_mapper=get_reddit_crypto_stats_error_mapper,
            request_options=request_options,
        )

    def get_reddit_crypto_token(
        self,
        symbol: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CryptoTokenSentiment, GetRedditCryptoTokenErrorBody]:
        """Returns the Reddit report for one crypto symbol.

        **Includes:**
        - ``buzz_score``: normalized Reddit activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_posts``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
        - ``daily_trend``: daily Reddit activity and sentiment values
        - ``top_mentions``: representative high-engagement Reddit posts or comments from the selected period

        Returns ``200`` with ``found: false`` when the symbol is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the symbol is unsupported.

        Args:
            symbol: Crypto symbol (e.g., BTC, $ETH, SOL)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/crypto/v1/token/{symbol}"
            ),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[CryptoTokenSentiment],
            error_mapper=get_reddit_crypto_token_error_mapper,
            request_options=request_options,
        )

    def get_reddit_crypto_token_mentions(
        self,
        symbol: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        include_inherited: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CryptoRawMentionsResponse, GetRedditCryptoTokenMentionsErrorBody]:
        """Returns raw Reddit mention rows for a specific crypto symbol within the live raw-data retention window.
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
            symbol: Crypto symbol (e.g., BTC, $ETH, SOL)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw mentions to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            include_inherited: Include inherited thread-context mentions in addition to direct symbol matches
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/crypto/v1/token/{symbol}/mentions"
            ),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[bool | None]("include_inherited", include_inherited),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[CryptoRawMentionsResponse],
            error_mapper=get_reddit_crypto_token_mentions_error_mapper,
            request_options=request_options,
        )

    def get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        symbol: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        include_inherited: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        CryptoRawMentionsResponse,
        GetRedditCryptoTokenMentionsAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody,
    ]:
        """Returns raw Reddit mention rows for a specific crypto symbol within the live raw-data retention window.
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
            symbol: Crypto symbol (e.g., BTC, $ETH, SOL)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of raw mentions to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            include_inherited: Include inherited thread-context mentions in addition to direct symbol matches
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/token/{symbol}/mentions"
            ),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[bool | None]("include_inherited", include_inherited),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[CryptoRawMentionsResponse],
            error_mapper=get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api_error_mapper,
            request_options=request_options,
        )

    def get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        symbol: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        CryptoTokenSentiment, GetRedditCryptoTokenAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
    ]:
        """Returns the detailed Reddit report for one crypto symbol.

        **Includes:**
        - ``buzz_score``: normalized Reddit activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_posts``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
        - ``daily_trend``: daily Reddit activity and sentiment values
        - ``top_mentions``: representative high-engagement Reddit posts or comments from the selected period

        Returns ``200`` with ``found: false`` when the symbol is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the symbol is unsupported.

        Args:
            symbol: Crypto symbol (e.g., BTC, $ETH, SOL)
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
                "/token/{symbol}"
            ),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[CryptoTokenSentiment],
            error_mapper=get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api_error_mapper,
            request_options=request_options,
        )

    def get_reddit_crypto_trending(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[CryptoTrendingToken], GetRedditCryptoTrendingErrorBody]:
        """Returns the crypto assets with the strongest Reddit discussion activity in the selected period, ranked by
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
            limit: Maximum tokens to return
            offset: Pagination offset
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/crypto/v1/trending"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[list[CryptoTrendingToken]],
            error_mapper=get_reddit_crypto_trending_error_mapper,
            request_options=request_options,
        )

    def get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[CryptoTrendingToken], GetRedditCryptoTrendingAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
    ]:
        """Returns the crypto assets with the strongest Reddit discussion activity in the selected period, ranked by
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
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum tokens to return
            offset: Pagination offset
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
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[list[CryptoTrendingToken]],
            error_mapper=get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api_error_mapper,
            request_options=request_options,
        )

    def search_reddit_crypto(
        self, q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CryptoSearchResponse, SearchRedditCryptoErrorBody]:
        """Search known crypto assets by symbol, name or alias. Results prioritize exact symbol matches first, then
        prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC calendar days.
        Summary ``mentions`` includes inherited thread-context mentions.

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
                "/reddit/crypto/v1/search"
            ),
            query_params=[param[str]("q", q), param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[CryptoSearchResponse],
            error_mapper=search_reddit_crypto_error_mapper,
            request_options=request_options,
        )

    def search_reddit_crypto1(
        self, q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CryptoSearchResponse, SearchRedditCrypto1ErrorBody]:
        """Search known crypto assets by symbol, name or alias. Results prioritize exact symbol matches first, then
        prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC calendar days.
        Summary ``mentions`` includes inherited thread-context mentions.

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
            decoder=json_decoder[CryptoSearchResponse],
            error_mapper=search_reddit_crypto1_error_mapper,
            request_options=request_options,
        )


class AsyncRedditCryptoWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def compare_reddit_crypto_tokens(
        self,
        symbols: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CryptoCompareResponse, CompareRedditCryptoTokensErrorBody]:
        """Compare up to 10 crypto symbols side by side over the same UTC calendar-day period.

        Use it for watchlists: one compact row per symbol. Results are sorted by ``buzz_score`` descending and include
        attributed ``mentions``, ``trend``, ``trend_history``, ``unique_posts``, ``subreddit_count``,
        ``sentiment_score``, ``bullish_pct``, ``bearish_pct`` and ``total_upvotes``. ``trend`` is activity momentum over
        the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement.
        For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today). Each requested symbol gets one row.
        Symbols without activity in the period, including unsupported ones, return zeroed metrics. Unsupported symbols
        have no name; use ``/search`` to check support.

        Args:
            symbols: Comma-separated symbols (e.g., BTC,ETH,SOL)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/crypto/v1/compare"
            ),
            query_params=[
                param[str]("symbols", symbols),
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[CryptoCompareResponse],
            error_mapper=compare_reddit_crypto_tokens_error_mapper,
            request_options=request_options,
        )

    async def compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        symbols: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        CryptoCompareResponse, CompareRedditCryptoTokensAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
    ]:
        """Compare up to 10 crypto symbols side by side over the same UTC calendar-day period.

        Use it when you already know the symbols and want a compact ranked table instead of full detail reports. Results
        are sorted by ``buzz_score`` descending and include attributed ``mentions``, ``trend``, ``trend_history``,
        ``unique_posts``, ``subreddit_count``, ``sentiment_score``, ``bullish_pct``, ``bearish_pct`` and
        ``total_upvotes``. ``trend`` is activity momentum over the current 3 UTC days vs previous 3 UTC days using
        mentions, upvotes and subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when
        ``to`` is today).

        Args:
            symbols: Comma-separated symbols (e.g., BTC,ETH,SOL)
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
                param[str]("symbols", symbols),
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[CryptoCompareResponse],
            error_mapper=compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api_error_mapper,
            request_options=request_options,
        )

    async def get_reddit_crypto_market_sentiment(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CryptoMarketSentimentResponse, GetRedditCryptoMarketSentimentErrorBody]:
        """Returns one reading for all Reddit crypto discussion: overall buzz, sentiment split, activity trend, breadth
        and the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall Reddit crypto discussion with its own trailing 90-day baseline:
        - around ``50`` = normal Reddit crypto activity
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
                "/reddit/crypto/v1/market-sentiment"
            ),
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[CryptoMarketSentimentResponse],
            error_mapper=get_reddit_crypto_market_sentiment_error_mapper,
            request_options=request_options,
        )

    async def get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        CryptoMarketSentimentResponse,
        GetRedditCryptoMarketSentimentAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody,
    ]:
        """Returns the service-level Reddit Crypto market sentiment snapshot across all tracked assets when you want a
        single Reddit-Crypto-wide market state instead of per-asset rankings. It includes service-wide buzz, sentiment
        split, activity trend, breadth metrics and the top drivers by current ``buzz_score``.

        ``buzz_score`` here means relative Reddit Crypto market heat, not pure bullishness. It measures how hot overall
        Reddit crypto discussion is versus Reddit Crypto's own trailing 90-day baseline:
        - around ``50`` = normal Reddit crypto activity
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
            decoder=async_json_decoder[CryptoMarketSentimentResponse],
            error_mapper=get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api_error_mapper,
            request_options=request_options,
        )

    async def get_reddit_crypto_stats(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CryptoStatsResponse, GetRedditCryptoStatsErrorBody]:
        """Returns high-level Reddit Crypto dataset coverage metrics.

        Includes:
        - total mention rows stored
        - number of distinct tracked symbols with data, exposed as ``unique_tokens``
        - today's UTC mention and distinct symbol counts, exposed as ``unique_tokens_today``
        - number of supported symbols, exposed as ``supported_tokens``

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/crypto/v1/stats"
            ),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[CryptoStatsResponse],
            error_mapper=get_reddit_crypto_stats_error_mapper,
            request_options=request_options,
        )

    async def get_reddit_crypto_token(
        self,
        symbol: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CryptoTokenSentiment, GetRedditCryptoTokenErrorBody]:
        """Returns the Reddit report for one crypto symbol.

        **Includes:**
        - ``buzz_score``: normalized Reddit activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_posts``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
        - ``daily_trend``: daily Reddit activity and sentiment values
        - ``top_mentions``: representative high-engagement Reddit posts or comments from the selected period

        Returns ``200`` with ``found: false`` when the symbol is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the symbol is unsupported.

        Args:
            symbol: Crypto symbol (e.g., BTC, $ETH, SOL)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/crypto/v1/token/{symbol}"
            ),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[CryptoTokenSentiment],
            error_mapper=get_reddit_crypto_token_error_mapper,
            request_options=request_options,
        )

    async def get_reddit_crypto_token_mentions(
        self,
        symbol: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        include_inherited: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CryptoRawMentionsResponse, GetRedditCryptoTokenMentionsErrorBody]:
        """Returns raw Reddit mention rows for a specific crypto symbol within the live raw-data retention window.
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
            symbol: Crypto symbol (e.g., BTC, $ETH, SOL)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw mentions to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            include_inherited: Include inherited thread-context mentions in addition to direct symbol matches
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/crypto/v1/token/{symbol}/mentions"
            ),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[bool | None]("include_inherited", include_inherited),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[CryptoRawMentionsResponse],
            error_mapper=get_reddit_crypto_token_mentions_error_mapper,
            request_options=request_options,
        )

    async def get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        symbol: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        include_inherited: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        CryptoRawMentionsResponse,
        GetRedditCryptoTokenMentionsAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody,
    ]:
        """Returns raw Reddit mention rows for a specific crypto symbol within the live raw-data retention window.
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
            symbol: Crypto symbol (e.g., BTC, $ETH, SOL)
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum number of raw mentions to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            include_inherited: Include inherited thread-context mentions in addition to direct symbol matches
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/token/{symbol}/mentions"
            ),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[bool | None]("include_inherited", include_inherited),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[CryptoRawMentionsResponse],
            error_mapper=get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api_error_mapper,
            request_options=request_options,
        )

    async def get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        symbol: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        CryptoTokenSentiment, GetRedditCryptoTokenAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
    ]:
        """Returns the detailed Reddit report for one crypto symbol.

        **Includes:**
        - ``buzz_score``: normalized Reddit activity score for the selected period
        - ``trend``: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and
            subreddit breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: directional sentiment signals
        - ``mentions``, ``unique_posts``, ``subreddit_count``, ``total_upvotes``: attributed volume and engagement
            signals, including inherited thread-context mentions
        - ``daily_trend``: daily Reddit activity and sentiment values
        - ``top_mentions``: representative high-engagement Reddit posts or comments from the selected period

        Returns ``200`` with ``found: false`` when the symbol is supported but this service has no qualifying data in
        the requested window. Returns ``404`` only when the symbol is unsupported.

        Args:
            symbol: Crypto symbol (e.g., BTC, $ETH, SOL)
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
                "/token/{symbol}"
            ),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("days", days),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[CryptoTokenSentiment],
            error_mapper=get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api_error_mapper,
            request_options=request_options,
        )

    async def get_reddit_crypto_trending(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[CryptoTrendingToken], GetRedditCryptoTrendingErrorBody]:
        """Returns the crypto assets with the strongest Reddit discussion activity in the selected period, ranked by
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
            limit: Maximum tokens to return
            offset: Pagination offset
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/reddit/crypto/v1/trending"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[list[CryptoTrendingToken]],
            error_mapper=get_reddit_crypto_trending_error_mapper,
            request_options=request_options,
        )

    async def get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        days: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[CryptoTrendingToken], GetRedditCryptoTrendingAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
    ]:
        """Returns the crypto assets with the strongest Reddit discussion activity in the selected period, ranked by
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
            days: Deprecated v1 compatibility shorthand. Prefer ``from`` and ``to`` for reproducible UTC date windows.
            limit: Maximum tokens to return
            offset: Pagination offset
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
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[list[CryptoTrendingToken]],
            error_mapper=get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api_error_mapper,
            request_options=request_options,
        )

    async def search_reddit_crypto(
        self, q: str, *, limit: int | None = 20, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CryptoSearchResponse, SearchRedditCryptoErrorBody]:
        """Search known crypto assets by symbol, name or alias. Results prioritize exact symbol matches first, then
        prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC calendar days.
        Summary ``mentions`` includes inherited thread-context mentions.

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
                "/reddit/crypto/v1/search"
            ),
            query_params=[param[str]("q", q), param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[CryptoSearchResponse],
            error_mapper=search_reddit_crypto_error_mapper,
            request_options=request_options,
        )

    async def search_reddit_crypto1(
        self, q: str, *, limit: int | None = 20, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CryptoSearchResponse, SearchRedditCrypto1ErrorBody]:
        """Search known crypto assets by symbol, name or alias. Results prioritize exact symbol matches first, then
        prefixes, then name/alias matches and include a compact ``summary`` block for the last 7 UTC calendar days.
        Summary ``mentions`` includes inherited thread-context mentions.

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
            decoder=async_json_decoder[CryptoSearchResponse],
            error_mapper=search_reddit_crypto1_error_mapper,
            request_options=request_options,
        )
