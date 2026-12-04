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
from ..errors.compare_polymarket_stocks_error import (
    ComparePolymarketStocksErrorBody,
    compare_polymarket_stocks_error_mapper,
)
from ..errors.get_polymarket_market_sentiment_error import (
    GetPolymarketMarketSentimentErrorBody,
    get_polymarket_market_sentiment_error_mapper,
)
from ..errors.get_polymarket_stats_error import GetPolymarketStatsErrorBody, get_polymarket_stats_error_mapper
from ..errors.get_polymarket_stock_error import GetPolymarketStockErrorBody, get_polymarket_stock_error_mapper
from ..errors.get_polymarket_stock_raw_mentions_error import (
    GetPolymarketStockRawMentionsErrorBody,
    get_polymarket_stock_raw_mentions_error_mapper,
)
from ..errors.get_polymarket_trending_countries_error import (
    GetPolymarketTrendingCountriesErrorBody,
    get_polymarket_trending_countries_error_mapper,
)
from ..errors.get_polymarket_trending_sectors_error import (
    GetPolymarketTrendingSectorsErrorBody,
    get_polymarket_trending_sectors_error_mapper,
)
from ..errors.get_polymarket_trending_stocks_error import (
    GetPolymarketTrendingStocksErrorBody,
    get_polymarket_trending_stocks_error_mapper,
)
from ..errors.search_polymarket_stocks_error import (
    SearchPolymarketStocksErrorBody,
    search_polymarket_stocks_error_mapper,
)
from ..models.enums.type import TypeOrStr
from ..models.polymarket_compare_response import PolymarketCompareResponse
from ..models.polymarket_market_sentiment_response import PolymarketMarketSentimentResponse
from ..models.polymarket_raw_mentions_response import PolymarketRawMentionsResponse
from ..models.polymarket_search_response import PolymarketSearchResponse
from ..models.polymarket_stats_response import PolymarketStatsResponse
from ..models.polymarket_stock_detail_response import PolymarketStockDetailResponse
from ..models.polymarket_trending_country import PolymarketTrendingCountry
from ..models.polymarket_trending_sector import PolymarketTrendingSector
from ..models.polymarket_trending_stock import PolymarketTrendingStock
from ..server.server import Server


class PolymarketStocks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PolymarketStocksWithRawResponse(client, server, auth)

    def compare_polymarket_stocks(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PolymarketCompareResponse:
        """Compare up to 10 stock or ETF tickers side by side using Polymarket market activity.

        Use it for watchlists: one compact row per ticker. Results are sorted by ``buzz_score`` descending and include
        ``trend``, ``trend_history``, ``trade_count``, ``market_count``, ``current_market_count``, ``unique_traders``,
        ``sentiment_score``, ``bullish_pct``, ``bearish_pct`` and ``total_liquidity``. ``trend`` is flow momentum over
        the current 3 UTC days vs previous 3 UTC days using trades, volume, market breadth and liquidity; not price
        movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today). Each requested ticker gets one
        row. Tickers are Instrument Graph keys, as on ``/stock/{ticker}``; keys used before the Graph switch are not
        rewritten. Keys without activity in the period, including keys that are not Graph keys, return zeroed metrics.
        Keys that are not Graph keys have no company name; use ``/search`` to find a key.

        Args:
            tickers: Comma-separated Instrument Graph keys (max 10), same grammar as ``/stock/{ticker}``. Keys that are
                not Graph keys return zero-activity rows without a company name.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Instrument Graph key lookup or database service unavailable; no legacy fallback is used
                Analytics request deadline exceeded Invalid compare item list ``error`` is ``CompareLimitError |
                ErrorResponse | HistoricalLimitError | Response422ComparepolymarketstocksComparePolymarketStocks |
                RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.compare_polymarket_stocks(
                tickers, from_=from_, to=to, request_options=request_options
            ),
        )

    def get_polymarket_market_sentiment(
        self, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> PolymarketMarketSentimentResponse:
        """Returns one reading for all stock-related Polymarket activity: overall buzz, sentiment split, activity trend,
        breadth and the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall Polymarket stock-market activity with its own trailing 90-day baseline:
        - around ``50`` = normal market activity
        - higher = more active than usual
        - lower = quieter than usual

        ``trend`` is flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market
        breadth and liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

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
                ``ErrorResponse | HistoricalLimitError |
                Response422GetpolymarketmarketsentimentGetPolymarketMarketSentiment | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_polymarket_market_sentiment(from_=from_, to=to, request_options=request_options)
        )

    def get_polymarket_stats(self, *, request_options: RequestOptionsOrDict | None = None) -> PolymarketStatsResponse:
        """Returns high-level database coverage metrics for the Polymarket stock dataset.

        Use this endpoint to understand how much market activity is indexed:
        - total aggregated trade activity
        - total distinct markets captured
        - unique stock tickers with indexed Polymarket market rows
        - currently open markets and tickers
        - today's UTC trade activity, traded markets and traded tickers
        - supported ticker count from the reference universe

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Rate limit exceeded Database temporarily unavailable Analytics request
                deadline exceeded ``error`` is ``ErrorResponse | RateLimitError | RawError``."""
        return unwrap(self._with_raw_response.get_polymarket_stats(request_options=request_options))

    def get_polymarket_stock(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PolymarketStockDetailResponse:
        """Returns Polymarket-based sentiment and activity for one stock ticker.

        The response combines:
        - Period metrics for the date window defined by ``from``/``to``.
        - Representative market-level evidence in ``top_mentions``.
        - A compact current market read in ``pulse``.

        **Fields:**
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: outcome-aware sentiment derived from Polymarket market
            prices and outcomes
        - ``buzz_score``: normalized activity score for the selected period; both bullish and bearish activity can
            increase buzz
        - ``trend``: recent flow momentum, comparing the current 3 UTC days with the previous 3 UTC days using trades,
            volume, market breadth and liquidity; this is not stock price movement
        - ``trade_count``, ``market_count``, ``unique_traders``, ``total_liquidity``: period activity, breadth, observed
            participation and liquidity
        - ``daily_trend``: daily activity and sentiment values for the selected window
        - ``top_mentions``: representative Polymarket markets behind the ticker-level signals, including market-level
            ``sentiment_score`` and ``buzz_score``
        - ``pulse``: compact current interpretation from the latest stored open-market snapshots

        **Notes:**
        - ``pulse`` describes the current state and does not repeat the aggregate fields. Use ``top_mentions`` for
            concrete market examples.
        - ``top_mentions`` includes only markets observed active/open in the selected period; ranking prioritizes
            outcome-aware directional evidence, keeps opposing signals visible when present, then uses trade count,
            market status, volume and liquidity as tie-breakers.
        - Prices, volume and liquidity in ``top_mentions`` come from the selected in-period snapshot, not necessarily
            the latest live market state.
        - ``active`` indicates whether the market is currently open, so older in-period evidence can now be inactive,
            resolved or expired.
        - ``market_status`` can be ``tradable``, ``open``, ``resolved``, ``expired`` or ``inactive``.
        - For windows longer than snapshot retention, aggregate metrics still come from daily aggregates, while
            ``top_mentions`` is limited to retained market snapshots.
        - ``ticker`` is an Instrument Graph key: a stock's company key (``SKHY`` for SK hynix, ``BNY``), an ETF's
            product key (``EWG``). Use ``/search`` to find a key by name or listing symbol.
        - Returns ``200`` with ``found: false`` when the key is a Graph key but this service has no qualifying data in
            the requested window. Returns ``404`` when the key is not a Graph key, including keys used before the Graph
            switch (for example ``BK``, ``DAX``); there is no fallback or redirect. Returns ``503`` when the key lookup
            is unavailable.

        Args:
            ticker: Instrument Graph key, case-insensitive: the company key for a stock (AAPL, BNY, BRK, SKHY), the
                product key for an ETF (SPY, EWG). 1-32 ASCII letters/digits with an optional documented venue suffix
                (SAP.DE). Share classes (BRK.A, BRK-B), cashtags and unknown suffixes return 422; other keys that are
                not Graph keys return 404. Listing aliases and keys used before the Graph switch are not accepted; use
                ``/search`` to find a company's key.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Instrument Graph key lookup or database service unavailable; no legacy fallback is used
                Analytics request deadline exceeded Unsupported ticker ``error`` is ``ErrorResponse |
                HistoricalLimitError | UnsupportedAssetError | Response422GetpolymarketstockGetPolymarketStock |
                RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_polymarket_stock(ticker, from_=from_, to=to, request_options=request_options)
        )

    def get_polymarket_stock_raw_mentions(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PolymarketRawMentionsResponse:
        """Returns raw Polymarket market snapshot rows for a specific ticker within the live raw-data retention window.
        **Professional account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - original market questions, prices, liquidity, volume, trade counters and timestamps
        - outcome-aware market price sentiment for individual snapshot rows
        - repeated snapshots for the same market over time

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - Graph keys with no rows return ``200`` with ``results=[]``
        - keys that are not Graph keys return ``404``, regardless of the requested window or offset; ``503`` when the
            key lookup is unavailable
        - The same ``condition_id`` can appear multiple times across different ``fetched_at`` snapshots
        - ``active`` indicates whether the market is currently open, using the latest stored state for that
            ``condition_id``; ``market_status`` compactly distinguishes ``tradable``, ``open``, ``resolved``,
            ``expired`` and ``inactive``
        - ``buy_trades`` and ``sell_trades`` are activity counters, not bullish/bearish sentiment

        Args:
            ticker: Instrument Graph key, case-insensitive: the company key for a stock (AAPL, BNY, BRK, SKHY), the
                product key for an ETF (SPY, EWG). 1-32 ASCII letters/digits with an optional documented venue suffix
                (SAP.DE). Share classes (BRK.A, BRK-B), cashtags and unknown suffixes return 422; other keys that are
                not Graph keys return 404. Listing aliases and keys used before the Graph switch are not accepted; use
                ``/search`` to find a company's key.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw Polymarket snapshot rows to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Instrument Graph key lookup or database service unavailable; no legacy fallback is used
                Analytics request deadline exceeded Unsupported ticker ``error`` is ``ErrorResponse |
                HistoricalLimitError | UnsupportedAssetError |
                Response422GetpolymarketstockrawmentionsGetPolymarketStockRawMentions | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_polymarket_stock_raw_mentions(
                ticker, from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def get_polymarket_trending_countries(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[PolymarketTrendingCountry]:
        """Returns the countries with the strongest aggregated Polymarket prediction-market activity in the selected
        period, ranked by ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market
            breadth and liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is
            today)
        - ``trade_count``, ``market_count``, ``unique_traders``, ``total_liquidity``: activity, breadth, observed
            participation and liquidity signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: outcome-aware market sentiment signals
        - ``top_tickers``: up to 5 tickers driving the country result

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum countries to return
            offset: Number of items to skip
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError |
                Response422GetpolymarkettrendingcountriesGetPolymarketTrendingCountries | RateLimitError |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_polymarket_trending_countries(
                from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def get_polymarket_trending_sectors(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[PolymarketTrendingSector]:
        """Returns the sectors with the strongest aggregated Polymarket prediction-market activity in the selected
        period, ranked by ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market
            breadth and liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is
            today)
        - ``trade_count``, ``market_count``, ``unique_traders``, ``total_liquidity``: activity, breadth, observed
            participation and liquidity signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: outcome-aware market sentiment signals
        - ``top_tickers``: up to 5 tickers driving the sector result

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum sectors to return
            offset: Number of items to skip
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError |
                Response422GetpolymarkettrendingsectorsGetPolymarketTrendingSectors | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_polymarket_trending_sectors(
                from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def get_polymarket_trending_stocks(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[PolymarketTrendingStock]:
        """Returns the stocks with the strongest Polymarket prediction-market activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking; bullish and bearish market activity can both
            rank highly
        - ``trend``: flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market
            breadth and liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is
            today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: outcome-aware market sentiment signals
        - ``trade_count``, ``market_count``, ``unique_traders``, ``total_liquidity``: activity, breadth, observed
            participation and liquidity signals
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values. For a closed
            single-day window with an available final Daily score, the final value equals ``buzz_score``; live and
            multi-day values can differ. Missing days are ``0.0``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum stocks to return
            offset: Number of items to skip
            type_: Filter by asset type. Omit or use 'all' for all assets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError |
                Response422GetpolymarkettrendingstocksGetPolymarketTrendingStocks | RateLimitError | RawError``."""
        return unwrap(
            self._with_raw_response.get_polymarket_trending_stocks(
                from_=from_, to=to, limit=limit, offset=offset, type_=type_, request_options=request_options
            ),
        )

    def search_polymarket_stocks(
        self, q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None
    ) -> PolymarketSearchResponse:
        """Search the Instrument Graph's stocks and ETFs by key, company name, alias or listing symbol, then enrich the
        matches with Polymarket activity. ``ticker`` is the Graph key every Polymarket endpoint accepts (a stock's
        company key, an ETF's product key); a listing symbol such as ``HXSCL`` finds its company here but is not
        accepted by other endpoints. Results prioritize exact key matches first, then prefixes, then name/alias matches,
        with Polymarket trade counts breaking ties, and include a compact ``summary`` block for the last 7 UTC calendar
        days.

        Args:
            q: Search query (minimum 2 non-$ characters after trimming)
            limit: Maximum number of results to return
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Rate limit exceeded Instrument Graph key lookup or database service
                unavailable; no legacy fallback is used Analytics request deadline exceeded Invalid search query
                parameters ``error`` is ``ErrorResponse | Response422SearchpolymarketstocksSearchPolymarketStocks |
                RateLimitError | RawError``."""
        return unwrap(self._with_raw_response.search_polymarket_stocks(q, limit=limit, request_options=request_options))

    @property
    def with_raw_response(self) -> PolymarketStocksWithRawResponse:
        return self._with_raw_response


class AsyncPolymarketStocks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPolymarketStocksWithRawResponse(client, server, auth)

    async def compare_polymarket_stocks(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PolymarketCompareResponse:
        """Compare up to 10 stock or ETF tickers side by side using Polymarket market activity.

        Use it for watchlists: one compact row per ticker. Results are sorted by ``buzz_score`` descending and include
        ``trend``, ``trend_history``, ``trade_count``, ``market_count``, ``current_market_count``, ``unique_traders``,
        ``sentiment_score``, ``bullish_pct``, ``bearish_pct`` and ``total_liquidity``. ``trend`` is flow momentum over
        the current 3 UTC days vs previous 3 UTC days using trades, volume, market breadth and liquidity; not price
        movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today). Each requested ticker gets one
        row. Tickers are Instrument Graph keys, as on ``/stock/{ticker}``; keys used before the Graph switch are not
        rewritten. Keys without activity in the period, including keys that are not Graph keys, return zeroed metrics.
        Keys that are not Graph keys have no company name; use ``/search`` to find a key.

        Args:
            tickers: Comma-separated Instrument Graph keys (max 10), same grammar as ``/stock/{ticker}``. Keys that are
                not Graph keys return zero-activity rows without a company name.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Instrument Graph key lookup or database service unavailable; no legacy fallback is used
                Analytics request deadline exceeded Invalid compare item list ``error`` is ``CompareLimitError |
                ErrorResponse | HistoricalLimitError | Response422ComparepolymarketstocksComparePolymarketStocks |
                RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.compare_polymarket_stocks(
                tickers, from_=from_, to=to, request_options=request_options
            ),
        )

    async def get_polymarket_market_sentiment(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PolymarketMarketSentimentResponse:
        """Returns one reading for all stock-related Polymarket activity: overall buzz, sentiment split, activity trend,
        breadth and the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall Polymarket stock-market activity with its own trailing 90-day baseline:
        - around ``50`` = normal market activity
        - higher = more active than usual
        - lower = quieter than usual

        ``trend`` is flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market
        breadth and liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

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
                ``ErrorResponse | HistoricalLimitError |
                Response422GetpolymarketmarketsentimentGetPolymarketMarketSentiment | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_polymarket_market_sentiment(
                from_=from_, to=to, request_options=request_options
            ),
        )

    async def get_polymarket_stats(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> PolymarketStatsResponse:
        """Returns high-level database coverage metrics for the Polymarket stock dataset.

        Use this endpoint to understand how much market activity is indexed:
        - total aggregated trade activity
        - total distinct markets captured
        - unique stock tickers with indexed Polymarket market rows
        - currently open markets and tickers
        - today's UTC trade activity, traded markets and traded tickers
        - supported ticker count from the reference universe

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Rate limit exceeded Database temporarily unavailable Analytics request
                deadline exceeded ``error`` is ``ErrorResponse | RateLimitError | RawError``."""
        return unwrap(await self._with_raw_response.get_polymarket_stats(request_options=request_options))

    async def get_polymarket_stock(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PolymarketStockDetailResponse:
        """Returns Polymarket-based sentiment and activity for one stock ticker.

        The response combines:
        - Period metrics for the date window defined by ``from``/``to``.
        - Representative market-level evidence in ``top_mentions``.
        - A compact current market read in ``pulse``.

        **Fields:**
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: outcome-aware sentiment derived from Polymarket market
            prices and outcomes
        - ``buzz_score``: normalized activity score for the selected period; both bullish and bearish activity can
            increase buzz
        - ``trend``: recent flow momentum, comparing the current 3 UTC days with the previous 3 UTC days using trades,
            volume, market breadth and liquidity; this is not stock price movement
        - ``trade_count``, ``market_count``, ``unique_traders``, ``total_liquidity``: period activity, breadth, observed
            participation and liquidity
        - ``daily_trend``: daily activity and sentiment values for the selected window
        - ``top_mentions``: representative Polymarket markets behind the ticker-level signals, including market-level
            ``sentiment_score`` and ``buzz_score``
        - ``pulse``: compact current interpretation from the latest stored open-market snapshots

        **Notes:**
        - ``pulse`` describes the current state and does not repeat the aggregate fields. Use ``top_mentions`` for
            concrete market examples.
        - ``top_mentions`` includes only markets observed active/open in the selected period; ranking prioritizes
            outcome-aware directional evidence, keeps opposing signals visible when present, then uses trade count,
            market status, volume and liquidity as tie-breakers.
        - Prices, volume and liquidity in ``top_mentions`` come from the selected in-period snapshot, not necessarily
            the latest live market state.
        - ``active`` indicates whether the market is currently open, so older in-period evidence can now be inactive,
            resolved or expired.
        - ``market_status`` can be ``tradable``, ``open``, ``resolved``, ``expired`` or ``inactive``.
        - For windows longer than snapshot retention, aggregate metrics still come from daily aggregates, while
            ``top_mentions`` is limited to retained market snapshots.
        - ``ticker`` is an Instrument Graph key: a stock's company key (``SKHY`` for SK hynix, ``BNY``), an ETF's
            product key (``EWG``). Use ``/search`` to find a key by name or listing symbol.
        - Returns ``200`` with ``found: false`` when the key is a Graph key but this service has no qualifying data in
            the requested window. Returns ``404`` when the key is not a Graph key, including keys used before the Graph
            switch (for example ``BK``, ``DAX``); there is no fallback or redirect. Returns ``503`` when the key lookup
            is unavailable.

        Args:
            ticker: Instrument Graph key, case-insensitive: the company key for a stock (AAPL, BNY, BRK, SKHY), the
                product key for an ETF (SPY, EWG). 1-32 ASCII letters/digits with an optional documented venue suffix
                (SAP.DE). Share classes (BRK.A, BRK-B), cashtags and unknown suffixes return 422; other keys that are
                not Graph keys return 404. Listing aliases and keys used before the Graph switch are not accepted; use
                ``/search`` to find a company's key.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Instrument Graph key lookup or database service unavailable; no legacy fallback is used
                Analytics request deadline exceeded Unsupported ticker ``error`` is ``ErrorResponse |
                HistoricalLimitError | UnsupportedAssetError | Response422GetpolymarketstockGetPolymarketStock |
                RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_polymarket_stock(
                ticker, from_=from_, to=to, request_options=request_options
            ),
        )

    async def get_polymarket_stock_raw_mentions(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PolymarketRawMentionsResponse:
        """Returns raw Polymarket market snapshot rows for a specific ticker within the live raw-data retention window.
        **Professional account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - original market questions, prices, liquidity, volume, trade counters and timestamps
        - outcome-aware market price sentiment for individual snapshot rows
        - repeated snapshots for the same market over time

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - Graph keys with no rows return ``200`` with ``results=[]``
        - keys that are not Graph keys return ``404``, regardless of the requested window or offset; ``503`` when the
            key lookup is unavailable
        - The same ``condition_id`` can appear multiple times across different ``fetched_at`` snapshots
        - ``active`` indicates whether the market is currently open, using the latest stored state for that
            ``condition_id``; ``market_status`` compactly distinguishes ``tradable``, ``open``, ``resolved``,
            ``expired`` and ``inactive``
        - ``buy_trades`` and ``sell_trades`` are activity counters, not bullish/bearish sentiment

        Args:
            ticker: Instrument Graph key, case-insensitive: the company key for a stock (AAPL, BNY, BRK, SKHY), the
                product key for an ETF (SPY, EWG). 1-32 ASCII letters/digits with an optional documented venue suffix
                (SAP.DE). Share classes (BRK.A, BRK-B), cashtags and unknown suffixes return 422; other keys that are
                not Graph keys return 404. Listing aliases and keys used before the Graph switch are not accepted; use
                ``/search`` to find a company's key.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw Polymarket snapshot rows to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Instrument Graph key lookup or database service unavailable; no legacy fallback is used
                Analytics request deadline exceeded Unsupported ticker ``error`` is ``ErrorResponse |
                HistoricalLimitError | UnsupportedAssetError |
                Response422GetpolymarketstockrawmentionsGetPolymarketStockRawMentions | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_polymarket_stock_raw_mentions(
                ticker, from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def get_polymarket_trending_countries(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[PolymarketTrendingCountry]:
        """Returns the countries with the strongest aggregated Polymarket prediction-market activity in the selected
        period, ranked by ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market
            breadth and liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is
            today)
        - ``trade_count``, ``market_count``, ``unique_traders``, ``total_liquidity``: activity, breadth, observed
            participation and liquidity signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: outcome-aware market sentiment signals
        - ``top_tickers``: up to 5 tickers driving the country result

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum countries to return
            offset: Number of items to skip
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError |
                Response422GetpolymarkettrendingcountriesGetPolymarketTrendingCountries | RateLimitError |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_polymarket_trending_countries(
                from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def get_polymarket_trending_sectors(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[PolymarketTrendingSector]:
        """Returns the sectors with the strongest aggregated Polymarket prediction-market activity in the selected
        period, ranked by ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market
            breadth and liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is
            today)
        - ``trade_count``, ``market_count``, ``unique_traders``, ``total_liquidity``: activity, breadth, observed
            participation and liquidity signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: outcome-aware market sentiment signals
        - ``top_tickers``: up to 5 tickers driving the sector result

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum sectors to return
            offset: Number of items to skip
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError |
                Response422GetpolymarkettrendingsectorsGetPolymarketTrendingSectors | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_polymarket_trending_sectors(
                from_=from_, to=to, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def get_polymarket_trending_stocks(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[PolymarketTrendingStock]:
        """Returns the stocks with the strongest Polymarket prediction-market activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking; bullish and bearish market activity can both
            rank highly
        - ``trend``: flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market
            breadth and liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is
            today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: outcome-aware market sentiment signals
        - ``trade_count``, ``market_count``, ``unique_traders``, ``total_liquidity``: activity, breadth, observed
            participation and liquidity signals
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values. For a closed
            single-day window with an available final Daily score, the final value equals ``buzz_score``; live and
            multi-day values can differ. Missing days are ``0.0``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum stocks to return
            offset: Number of items to skip
            type_: Filter by asset type. Omit or use 'all' for all assets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Historical data limit exceeded Rate limit exceeded Invalid period or query
                parameters Database temporarily unavailable Analytics request deadline exceeded ``error`` is
                ``ErrorResponse | HistoricalLimitError |
                Response422GetpolymarkettrendingstocksGetPolymarketTrendingStocks | RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_polymarket_trending_stocks(
                from_=from_, to=to, limit=limit, offset=offset, type_=type_, request_options=request_options
            ),
        )

    async def search_polymarket_stocks(
        self, q: str, *, limit: int | None = 20, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> PolymarketSearchResponse:
        """Search the Instrument Graph's stocks and ETFs by key, company name, alias or listing symbol, then enrich the
        matches with Polymarket activity. ``ticker`` is the Graph key every Polymarket endpoint accepts (a stock's
        company key, an ETF's product key); a listing symbol such as ``HXSCL`` finds its company here but is not
        accepted by other endpoints. Results prioritize exact key matches first, then prefixes, then name/alias matches,
        with Polymarket trade counts breaking ties, and include a compact ``summary`` block for the last 7 UTC calendar
        days.

        Args:
            q: Search query (minimum 2 non-$ characters after trimming)
            limit: Maximum number of results to return
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Rate limit exceeded Instrument Graph key lookup or database service
                unavailable; no legacy fallback is used Analytics request deadline exceeded Invalid search query
                parameters ``error`` is ``ErrorResponse | Response422SearchpolymarketstocksSearchPolymarketStocks |
                RateLimitError | RawError``."""
        return unwrap(
            await self._with_raw_response.search_polymarket_stocks(q, limit=limit, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncPolymarketStocksWithRawResponse:
        return self._with_raw_response


class PolymarketStocksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def compare_polymarket_stocks(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PolymarketCompareResponse, ComparePolymarketStocksErrorBody]:
        """Compare up to 10 stock or ETF tickers side by side using Polymarket market activity.

        Use it for watchlists: one compact row per ticker. Results are sorted by ``buzz_score`` descending and include
        ``trend``, ``trend_history``, ``trade_count``, ``market_count``, ``current_market_count``, ``unique_traders``,
        ``sentiment_score``, ``bullish_pct``, ``bearish_pct`` and ``total_liquidity``. ``trend`` is flow momentum over
        the current 3 UTC days vs previous 3 UTC days using trades, volume, market breadth and liquidity; not price
        movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today). Each requested ticker gets one
        row. Tickers are Instrument Graph keys, as on ``/stock/{ticker}``; keys used before the Graph switch are not
        rewritten. Keys without activity in the period, including keys that are not Graph keys, return zeroed metrics.
        Keys that are not Graph keys have no company name; use ``/search`` to find a key.

        Args:
            tickers: Comma-separated Instrument Graph keys (max 10), same grammar as ``/stock/{ticker}``. Keys that are
                not Graph keys return zero-activity rows without a company name.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/polymarket/stocks/v1/compare"
            ),
            query_params=[
                param[str]("tickers", tickers),
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[PolymarketCompareResponse],
            error_mapper=compare_polymarket_stocks_error_mapper,
            request_options=request_options,
        )

    def get_polymarket_market_sentiment(
        self, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[PolymarketMarketSentimentResponse, GetPolymarketMarketSentimentErrorBody]:
        """Returns one reading for all stock-related Polymarket activity: overall buzz, sentiment split, activity trend,
        breadth and the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall Polymarket stock-market activity with its own trailing 90-day baseline:
        - around ``50`` = normal market activity
        - higher = more active than usual
        - lower = quieter than usual

        ``trend`` is flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market
        breadth and liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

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
                "/polymarket/stocks/v1/market-sentiment"
            ),
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[PolymarketMarketSentimentResponse],
            error_mapper=get_polymarket_market_sentiment_error_mapper,
            request_options=request_options,
        )

    def get_polymarket_stats(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[PolymarketStatsResponse, GetPolymarketStatsErrorBody]:
        """Returns high-level database coverage metrics for the Polymarket stock dataset.

        Use this endpoint to understand how much market activity is indexed:
        - total aggregated trade activity
        - total distinct markets captured
        - unique stock tickers with indexed Polymarket market rows
        - currently open markets and tickers
        - today's UTC trade activity, traded markets and traded tickers
        - supported ticker count from the reference universe

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/polymarket/stocks/v1/stats"
            ),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[PolymarketStatsResponse],
            error_mapper=get_polymarket_stats_error_mapper,
            request_options=request_options,
        )

    def get_polymarket_stock(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PolymarketStockDetailResponse, GetPolymarketStockErrorBody]:
        """Returns Polymarket-based sentiment and activity for one stock ticker.

        The response combines:
        - Period metrics for the date window defined by ``from``/``to``.
        - Representative market-level evidence in ``top_mentions``.
        - A compact current market read in ``pulse``.

        **Fields:**
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: outcome-aware sentiment derived from Polymarket market
            prices and outcomes
        - ``buzz_score``: normalized activity score for the selected period; both bullish and bearish activity can
            increase buzz
        - ``trend``: recent flow momentum, comparing the current 3 UTC days with the previous 3 UTC days using trades,
            volume, market breadth and liquidity; this is not stock price movement
        - ``trade_count``, ``market_count``, ``unique_traders``, ``total_liquidity``: period activity, breadth, observed
            participation and liquidity
        - ``daily_trend``: daily activity and sentiment values for the selected window
        - ``top_mentions``: representative Polymarket markets behind the ticker-level signals, including market-level
            ``sentiment_score`` and ``buzz_score``
        - ``pulse``: compact current interpretation from the latest stored open-market snapshots

        **Notes:**
        - ``pulse`` describes the current state and does not repeat the aggregate fields. Use ``top_mentions`` for
            concrete market examples.
        - ``top_mentions`` includes only markets observed active/open in the selected period; ranking prioritizes
            outcome-aware directional evidence, keeps opposing signals visible when present, then uses trade count,
            market status, volume and liquidity as tie-breakers.
        - Prices, volume and liquidity in ``top_mentions`` come from the selected in-period snapshot, not necessarily
            the latest live market state.
        - ``active`` indicates whether the market is currently open, so older in-period evidence can now be inactive,
            resolved or expired.
        - ``market_status`` can be ``tradable``, ``open``, ``resolved``, ``expired`` or ``inactive``.
        - For windows longer than snapshot retention, aggregate metrics still come from daily aggregates, while
            ``top_mentions`` is limited to retained market snapshots.
        - ``ticker`` is an Instrument Graph key: a stock's company key (``SKHY`` for SK hynix, ``BNY``), an ETF's
            product key (``EWG``). Use ``/search`` to find a key by name or listing symbol.
        - Returns ``200`` with ``found: false`` when the key is a Graph key but this service has no qualifying data in
            the requested window. Returns ``404`` when the key is not a Graph key, including keys used before the Graph
            switch (for example ``BK``, ``DAX``); there is no fallback or redirect. Returns ``503`` when the key lookup
            is unavailable.

        Args:
            ticker: Instrument Graph key, case-insensitive: the company key for a stock (AAPL, BNY, BRK, SKHY), the
                product key for an ETF (SPY, EWG). 1-32 ASCII letters/digits with an optional documented venue suffix
                (SAP.DE). Share classes (BRK.A, BRK-B), cashtags and unknown suffixes return 422; other keys that are
                not Graph keys return 404. Listing aliases and keys used before the Graph switch are not accepted; use
                ``/search`` to find a company's key.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/polymarket/stocks/v1/stock/{ticker}"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[PolymarketStockDetailResponse],
            error_mapper=get_polymarket_stock_error_mapper,
            request_options=request_options,
        )

    def get_polymarket_stock_raw_mentions(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PolymarketRawMentionsResponse, GetPolymarketStockRawMentionsErrorBody]:
        """Returns raw Polymarket market snapshot rows for a specific ticker within the live raw-data retention window.
        **Professional account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - original market questions, prices, liquidity, volume, trade counters and timestamps
        - outcome-aware market price sentiment for individual snapshot rows
        - repeated snapshots for the same market over time

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - Graph keys with no rows return ``200`` with ``results=[]``
        - keys that are not Graph keys return ``404``, regardless of the requested window or offset; ``503`` when the
            key lookup is unavailable
        - The same ``condition_id`` can appear multiple times across different ``fetched_at`` snapshots
        - ``active`` indicates whether the market is currently open, using the latest stored state for that
            ``condition_id``; ``market_status`` compactly distinguishes ``tradable``, ``open``, ``resolved``,
            ``expired`` and ``inactive``
        - ``buy_trades`` and ``sell_trades`` are activity counters, not bullish/bearish sentiment

        Args:
            ticker: Instrument Graph key, case-insensitive: the company key for a stock (AAPL, BNY, BRK, SKHY), the
                product key for an ETF (SPY, EWG). 1-32 ASCII letters/digits with an optional documented venue suffix
                (SAP.DE). Share classes (BRK.A, BRK-B), cashtags and unknown suffixes return 422; other keys that are
                not Graph keys return 404. Listing aliases and keys used before the Graph switch are not accepted; use
                ``/search`` to find a company's key.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw Polymarket snapshot rows to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/polymarket/stocks/v1/stock/{ticker}/mentions"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[PolymarketRawMentionsResponse],
            error_mapper=get_polymarket_stock_raw_mentions_error_mapper,
            request_options=request_options,
        )

    def get_polymarket_trending_countries(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[PolymarketTrendingCountry], GetPolymarketTrendingCountriesErrorBody]:
        """Returns the countries with the strongest aggregated Polymarket prediction-market activity in the selected
        period, ranked by ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market
            breadth and liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is
            today)
        - ``trade_count``, ``market_count``, ``unique_traders``, ``total_liquidity``: activity, breadth, observed
            participation and liquidity signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: outcome-aware market sentiment signals
        - ``top_tickers``: up to 5 tickers driving the country result

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum countries to return
            offset: Number of items to skip
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/polymarket/stocks/v1/trending/countries"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[list[PolymarketTrendingCountry]],
            error_mapper=get_polymarket_trending_countries_error_mapper,
            request_options=request_options,
        )

    def get_polymarket_trending_sectors(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[PolymarketTrendingSector], GetPolymarketTrendingSectorsErrorBody]:
        """Returns the sectors with the strongest aggregated Polymarket prediction-market activity in the selected
        period, ranked by ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market
            breadth and liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is
            today)
        - ``trade_count``, ``market_count``, ``unique_traders``, ``total_liquidity``: activity, breadth, observed
            participation and liquidity signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: outcome-aware market sentiment signals
        - ``top_tickers``: up to 5 tickers driving the sector result

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum sectors to return
            offset: Number of items to skip
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/polymarket/stocks/v1/trending/sectors"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[list[PolymarketTrendingSector]],
            error_mapper=get_polymarket_trending_sectors_error_mapper,
            request_options=request_options,
        )

    def get_polymarket_trending_stocks(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[PolymarketTrendingStock], GetPolymarketTrendingStocksErrorBody]:
        """Returns the stocks with the strongest Polymarket prediction-market activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking; bullish and bearish market activity can both
            rank highly
        - ``trend``: flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market
            breadth and liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is
            today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: outcome-aware market sentiment signals
        - ``trade_count``, ``market_count``, ``unique_traders``, ``total_liquidity``: activity, breadth, observed
            participation and liquidity signals
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values. For a closed
            single-day window with an available final Daily score, the final value equals ``buzz_score``; live and
            multi-day values can differ. Missing days are ``0.0``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum stocks to return
            offset: Number of items to skip
            type_: Filter by asset type. Omit or use 'all' for all assets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/polymarket/stocks/v1/trending"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[TypeOrStr | None]("type", type_),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[list[PolymarketTrendingStock]],
            error_mapper=get_polymarket_trending_stocks_error_mapper,
            request_options=request_options,
        )

    def search_polymarket_stocks(
        self, q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[PolymarketSearchResponse, SearchPolymarketStocksErrorBody]:
        """Search the Instrument Graph's stocks and ETFs by key, company name, alias or listing symbol, then enrich the
        matches with Polymarket activity. ``ticker`` is the Graph key every Polymarket endpoint accepts (a stock's
        company key, an ETF's product key); a listing symbol such as ``HXSCL`` finds its company here but is not
        accepted by other endpoints. Results prioritize exact key matches first, then prefixes, then name/alias matches,
        with Polymarket trade counts breaking ties, and include a compact ``summary`` block for the last 7 UTC calendar
        days.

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
                "/polymarket/stocks/v1/search"
            ),
            query_params=[param[str]("q", q), param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[PolymarketSearchResponse],
            error_mapper=search_polymarket_stocks_error_mapper,
            request_options=request_options,
        )


class AsyncPolymarketStocksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def compare_polymarket_stocks(
        self,
        tickers: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PolymarketCompareResponse, ComparePolymarketStocksErrorBody]:
        """Compare up to 10 stock or ETF tickers side by side using Polymarket market activity.

        Use it for watchlists: one compact row per ticker. Results are sorted by ``buzz_score`` descending and include
        ``trend``, ``trend_history``, ``trade_count``, ``market_count``, ``current_market_count``, ``unique_traders``,
        ``sentiment_score``, ``bullish_pct``, ``bearish_pct`` and ``total_liquidity``. ``trend`` is flow momentum over
        the current 3 UTC days vs previous 3 UTC days using trades, volume, market breadth and liquidity; not price
        movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today). Each requested ticker gets one
        row. Tickers are Instrument Graph keys, as on ``/stock/{ticker}``; keys used before the Graph switch are not
        rewritten. Keys without activity in the period, including keys that are not Graph keys, return zeroed metrics.
        Keys that are not Graph keys have no company name; use ``/search`` to find a key.

        Args:
            tickers: Comma-separated Instrument Graph keys (max 10), same grammar as ``/stock/{ticker}``. Keys that are
                not Graph keys return zero-activity rows without a company name.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/polymarket/stocks/v1/compare"
            ),
            query_params=[
                param[str]("tickers", tickers),
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[PolymarketCompareResponse],
            error_mapper=compare_polymarket_stocks_error_mapper,
            request_options=request_options,
        )

    async def get_polymarket_market_sentiment(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PolymarketMarketSentimentResponse, GetPolymarketMarketSentimentErrorBody]:
        """Returns one reading for all stock-related Polymarket activity: overall buzz, sentiment split, activity trend,
        breadth and the ``drivers`` behind it, ranked by ``buzz_score``.

        Here ``buzz_score`` compares overall Polymarket stock-market activity with its own trailing 90-day baseline:
        - around ``50`` = normal market activity
        - higher = more active than usual
        - lower = quieter than usual

        ``trend`` is flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market
        breadth and liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today).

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
                "/polymarket/stocks/v1/market-sentiment"
            ),
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[PolymarketMarketSentimentResponse],
            error_mapper=get_polymarket_market_sentiment_error_mapper,
            request_options=request_options,
        )

    async def get_polymarket_stats(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[PolymarketStatsResponse, GetPolymarketStatsErrorBody]:
        """Returns high-level database coverage metrics for the Polymarket stock dataset.

        Use this endpoint to understand how much market activity is indexed:
        - total aggregated trade activity
        - total distinct markets captured
        - unique stock tickers with indexed Polymarket market rows
        - currently open markets and tickers
        - today's UTC trade activity, traded markets and traded tickers
        - supported ticker count from the reference universe

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/polymarket/stocks/v1/stats"
            ),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[PolymarketStatsResponse],
            error_mapper=get_polymarket_stats_error_mapper,
            request_options=request_options,
        )

    async def get_polymarket_stock(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PolymarketStockDetailResponse, GetPolymarketStockErrorBody]:
        """Returns Polymarket-based sentiment and activity for one stock ticker.

        The response combines:
        - Period metrics for the date window defined by ``from``/``to``.
        - Representative market-level evidence in ``top_mentions``.
        - A compact current market read in ``pulse``.

        **Fields:**
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: outcome-aware sentiment derived from Polymarket market
            prices and outcomes
        - ``buzz_score``: normalized activity score for the selected period; both bullish and bearish activity can
            increase buzz
        - ``trend``: recent flow momentum, comparing the current 3 UTC days with the previous 3 UTC days using trades,
            volume, market breadth and liquidity; this is not stock price movement
        - ``trade_count``, ``market_count``, ``unique_traders``, ``total_liquidity``: period activity, breadth, observed
            participation and liquidity
        - ``daily_trend``: daily activity and sentiment values for the selected window
        - ``top_mentions``: representative Polymarket markets behind the ticker-level signals, including market-level
            ``sentiment_score`` and ``buzz_score``
        - ``pulse``: compact current interpretation from the latest stored open-market snapshots

        **Notes:**
        - ``pulse`` describes the current state and does not repeat the aggregate fields. Use ``top_mentions`` for
            concrete market examples.
        - ``top_mentions`` includes only markets observed active/open in the selected period; ranking prioritizes
            outcome-aware directional evidence, keeps opposing signals visible when present, then uses trade count,
            market status, volume and liquidity as tie-breakers.
        - Prices, volume and liquidity in ``top_mentions`` come from the selected in-period snapshot, not necessarily
            the latest live market state.
        - ``active`` indicates whether the market is currently open, so older in-period evidence can now be inactive,
            resolved or expired.
        - ``market_status`` can be ``tradable``, ``open``, ``resolved``, ``expired`` or ``inactive``.
        - For windows longer than snapshot retention, aggregate metrics still come from daily aggregates, while
            ``top_mentions`` is limited to retained market snapshots.
        - ``ticker`` is an Instrument Graph key: a stock's company key (``SKHY`` for SK hynix, ``BNY``), an ETF's
            product key (``EWG``). Use ``/search`` to find a key by name or listing symbol.
        - Returns ``200`` with ``found: false`` when the key is a Graph key but this service has no qualifying data in
            the requested window. Returns ``404`` when the key is not a Graph key, including keys used before the Graph
            switch (for example ``BK``, ``DAX``); there is no fallback or redirect. Returns ``503`` when the key lookup
            is unavailable.

        Args:
            ticker: Instrument Graph key, case-insensitive: the company key for a stock (AAPL, BNY, BRK, SKHY), the
                product key for an ETF (SPY, EWG). 1-32 ASCII letters/digits with an optional documented venue suffix
                (SAP.DE). Share classes (BRK.A, BRK-B), cashtags and unknown suffixes return 422; other keys that are
                not Graph keys return 404. Listing aliases and keys used before the Graph switch are not accepted; use
                ``/search`` to find a company's key.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/polymarket/stocks/v1/stock/{ticker}"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[param[Date | None]("from", from_), param[Date | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[PolymarketStockDetailResponse],
            error_mapper=get_polymarket_stock_error_mapper,
            request_options=request_options,
        )

    async def get_polymarket_stock_raw_mentions(
        self,
        ticker: str,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PolymarketRawMentionsResponse, GetPolymarketStockRawMentionsErrorBody]:
        """Returns raw Polymarket market snapshot rows for a specific ticker within the live raw-data retention window.
        **Professional account required.** Free and Hobby accounts cannot use this endpoint.

        **Use this endpoint when you need:**
        - original market questions, prices, liquidity, volume, trade counters and timestamps
        - outcome-aware market price sentiment for individual snapshot rows
        - repeated snapshots for the same market over time

        **Notes:**
        - Use ``from`` and ``to`` for explicit UTC date windows
        - Results are ordered newest first and support deterministic ``offset`` + ``limit`` pagination
        - Graph keys with no rows return ``200`` with ``results=[]``
        - keys that are not Graph keys return ``404``, regardless of the requested window or offset; ``503`` when the
            key lookup is unavailable
        - The same ``condition_id`` can appear multiple times across different ``fetched_at`` snapshots
        - ``active`` indicates whether the market is currently open, using the latest stored state for that
            ``condition_id``; ``market_status`` compactly distinguishes ``tradable``, ``open``, ``resolved``,
            ``expired`` and ``inactive``
        - ``buy_trades`` and ``sell_trades`` are activity counters, not bullish/bearish sentiment

        Args:
            ticker: Instrument Graph key, case-insensitive: the company key for a stock (AAPL, BNY, BRK, SKHY), the
                product key for an ETF (SPY, EWG). 1-32 ASCII letters/digits with an optional documented venue suffix
                (SAP.DE). Share classes (BRK.A, BRK-B), cashtags and unknown suffixes return 422; other keys that are
                not Graph keys return 404. Listing aliases and keys used before the Graph switch are not accepted; use
                ``/search`` to find a company's key.
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum number of raw Polymarket snapshot rows to return
            offset: Number of raw mention rows to skip for offset-based pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/polymarket/stocks/v1/stock/{ticker}/mentions"
            ),
            path_params=[param[str]("ticker", ticker)],
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[PolymarketRawMentionsResponse],
            error_mapper=get_polymarket_stock_raw_mentions_error_mapper,
            request_options=request_options,
        )

    async def get_polymarket_trending_countries(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[PolymarketTrendingCountry], GetPolymarketTrendingCountriesErrorBody]:
        """Returns the countries with the strongest aggregated Polymarket prediction-market activity in the selected
        period, ranked by ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market
            breadth and liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is
            today)
        - ``trade_count``, ``market_count``, ``unique_traders``, ``total_liquidity``: activity, breadth, observed
            participation and liquidity signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: outcome-aware market sentiment signals
        - ``top_tickers``: up to 5 tickers driving the country result

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum countries to return
            offset: Number of items to skip
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/polymarket/stocks/v1/trending/countries"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[list[PolymarketTrendingCountry]],
            error_mapper=get_polymarket_trending_countries_error_mapper,
            request_options=request_options,
        )

    async def get_polymarket_trending_sectors(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[PolymarketTrendingSector], GetPolymarketTrendingSectorsErrorBody]:
        """Returns the sectors with the strongest aggregated Polymarket prediction-market activity in the selected
        period, ranked by ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking
        - ``trend``: flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market
            breadth and liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is
            today)
        - ``trade_count``, ``market_count``, ``unique_traders``, ``total_liquidity``: activity, breadth, observed
            participation and liquidity signals
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: outcome-aware market sentiment signals
        - ``top_tickers``: up to 5 tickers driving the sector result

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum sectors to return
            offset: Number of items to skip
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/polymarket/stocks/v1/trending/sectors"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[list[PolymarketTrendingSector]],
            error_mapper=get_polymarket_trending_sectors_error_mapper,
            request_options=request_options,
        )

    async def get_polymarket_trending_stocks(
        self,
        *,
        from_: Date | None = None,
        to: Date | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        type_: TypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[PolymarketTrendingStock], GetPolymarketTrendingStocksErrorBody]:
        """Returns the stocks with the strongest Polymarket prediction-market activity in the selected period, ranked by
        ``buzz_score``.

        **Includes:**
        - ``buzz_score``: normalized 0-100 activity score used for ranking; bullish and bearish market activity can both
            rank highly
        - ``trend``: flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market
            breadth and liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is
            today)
        - ``sentiment_score``, ``bullish_pct``, ``bearish_pct``: outcome-aware market sentiment signals
        - ``trade_count``, ``market_count``, ``unique_traders``, ``total_liquidity``: activity, breadth, observed
            participation and liquidity signals
        - ``trend_history``: independent UTC-day buzz scores, oldest to newest; minimum 7 values. For a closed
            single-day window with an available final Daily score, the final value equals ``buzz_score``; live and
            multi-day values can differ. Missing days are ``0.0``

        Args:
            from_: Start date in YYYY-MM-DD. Inclusive UTC date.
            to: End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.
            limit: Maximum stocks to return
            offset: Number of items to skip
            type_: Filter by asset type. Omit or use 'all' for all assets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_adanos_market_sentiment_api_documentation_health_check_api(
                "/polymarket/stocks/v1/trending"
            ),
            query_params=[
                param[Date | None]("from", from_),
                param[Date | None]("to", to),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[TypeOrStr | None]("type", type_),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[list[PolymarketTrendingStock]],
            error_mapper=get_polymarket_trending_stocks_error_mapper,
            request_options=request_options,
        )

    async def search_polymarket_stocks(
        self, q: str, *, limit: int | None = 20, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[PolymarketSearchResponse, SearchPolymarketStocksErrorBody]:
        """Search the Instrument Graph's stocks and ETFs by key, company name, alias or listing symbol, then enrich the
        matches with Polymarket activity. ``ticker`` is the Graph key every Polymarket endpoint accepts (a stock's
        company key, an ETF's product key); a listing symbol such as ``HXSCL`` finds its company here but is not
        accepted by other endpoints. Results prioritize exact key matches first, then prefixes, then name/alias matches,
        with Polymarket trade counts breaking ties, and include a compact ``summary`` block for the last 7 UTC calendar
        days.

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
                "/polymarket/stocks/v1/search"
            ),
            query_params=[param[str]("q", q), param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[PolymarketSearchResponse],
            error_mapper=search_polymarket_stocks_error_mapper,
            request_options=request_options,
        )
