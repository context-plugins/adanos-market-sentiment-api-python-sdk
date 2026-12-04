<!-- Generated file — do not edit; regenerated with the SDK. -->

# PolymarketStocks — operations

Accessor: `client.polymarket_stocks` · Source: `adanos_market_sentiment_api/apis/polymarket_stocks.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.polymarket_stocks.compare_polymarket_stocks

- **Route**: `GET /polymarket/stocks/v1/compare`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def compare_polymarket_stocks(tickers: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tickers`
- **Params**: `tickers` — query · `from_` — query `from` · `to` — query
- **Returns (parsed)**: `PolymarketCompareResponse`
- **Returns (raw)**: `ApiResult[PolymarketCompareResponse, ComparePolymarketStocksErrorBody]`
- **Error**: `ComparePolymarketStocksErrorBody` — **Case A (typed)**
- **Error arms**: `CompareLimitError` [400] · `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422ComparepolymarketstocksComparePolymarketStocks` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PolymarketCompareResponse` | `adanos_market_sentiment_api/models/polymarket_compare_response.py` |
| `ComparePolymarketStocksErrorBody` | `adanos_market_sentiment_api/errors/compare_polymarket_stocks_error.py` |
| `CompareLimitError` | `adanos_market_sentiment_api/models/compare_limit_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422ComparepolymarketstocksComparePolymarketStocks` | `adanos_market_sentiment_api/models/unions/response422_comparepolymarketstocks_compare_polymarket_stocks.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.polymarket_stocks.get_polymarket_market_sentiment

- **Route**: `GET /polymarket/stocks/v1/market-sentiment`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_polymarket_market_sentiment(*, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query
- **Returns (parsed)**: `PolymarketMarketSentimentResponse`
- **Returns (raw)**: `ApiResult[PolymarketMarketSentimentResponse, GetPolymarketMarketSentimentErrorBody]`
- **Error**: `GetPolymarketMarketSentimentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422GetpolymarketmarketsentimentGetPolymarketMarketSentiment` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PolymarketMarketSentimentResponse` | `adanos_market_sentiment_api/models/polymarket_market_sentiment_response.py` |
| `GetPolymarketMarketSentimentErrorBody` | `adanos_market_sentiment_api/errors/get_polymarket_market_sentiment_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetpolymarketmarketsentimentGetPolymarketMarketSentiment` | `adanos_market_sentiment_api/models/unions/response422_getpolymarketmarketsentiment_get_polymarket_market_sentiment.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.polymarket_stocks.get_polymarket_stats

- **Route**: `GET /polymarket/stocks/v1/stats`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_polymarket_stats(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `PolymarketStatsResponse`
- **Returns (raw)**: `ApiResult[PolymarketStatsResponse, GetPolymarketStatsErrorBody]`
- **Error**: `GetPolymarketStatsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PolymarketStatsResponse` | `adanos_market_sentiment_api/models/polymarket_stats_response.py` |
| `GetPolymarketStatsErrorBody` | `adanos_market_sentiment_api/errors/get_polymarket_stats_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.polymarket_stocks.get_polymarket_stock

- **Route**: `GET /polymarket/stocks/v1/stock/{ticker}`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_polymarket_stock(ticker: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ticker`
- **Params**: `ticker` — path · `from_` — query `from` · `to` — query
- **Returns (parsed)**: `PolymarketStockDetailResponse`
- **Returns (raw)**: `ApiResult[PolymarketStockDetailResponse, GetPolymarketStockErrorBody]`
- **Error**: `GetPolymarketStockErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `UnsupportedAssetError` [404] · `Response422GetpolymarketstockGetPolymarketStock` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PolymarketStockDetailResponse` | `adanos_market_sentiment_api/models/polymarket_stock_detail_response.py` |
| `GetPolymarketStockErrorBody` | `adanos_market_sentiment_api/errors/get_polymarket_stock_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `UnsupportedAssetError` | `adanos_market_sentiment_api/models/unsupported_asset_error.py` |
| `Response422GetpolymarketstockGetPolymarketStock` | `adanos_market_sentiment_api/models/unions/response422_getpolymarketstock_get_polymarket_stock.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.polymarket_stocks.get_polymarket_stock_raw_mentions

- **Route**: `GET /polymarket/stocks/v1/stock/{ticker}/mentions`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_polymarket_stock_raw_mentions(ticker: str, *, from_: Date | None = None, to: Date | None = None, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ticker`
- **Params**: `ticker` — path · `from_` — query `from` · `to` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `PolymarketRawMentionsResponse`
- **Returns (raw)**: `ApiResult[PolymarketRawMentionsResponse, GetPolymarketStockRawMentionsErrorBody]`
- **Error**: `GetPolymarketStockRawMentionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `UnsupportedAssetError` [404] · `Response422GetpolymarketstockrawmentionsGetPolymarketStockRawMentions` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PolymarketRawMentionsResponse` | `adanos_market_sentiment_api/models/polymarket_raw_mentions_response.py` |
| `GetPolymarketStockRawMentionsErrorBody` | `adanos_market_sentiment_api/errors/get_polymarket_stock_raw_mentions_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `UnsupportedAssetError` | `adanos_market_sentiment_api/models/unsupported_asset_error.py` |
| `Response422GetpolymarketstockrawmentionsGetPolymarketStockRawMentions` | `adanos_market_sentiment_api/models/unions/response422_getpolymarketstockrawmentions_get_polymarket_stock_raw_mentions.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.polymarket_stocks.get_polymarket_trending_countries

- **Route**: `GET /polymarket/stocks/v1/trending/countries`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_polymarket_trending_countries(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `list[PolymarketTrendingCountry]`
- **Returns (raw)**: `ApiResult[list[PolymarketTrendingCountry], GetPolymarketTrendingCountriesErrorBody]`
- **Error**: `GetPolymarketTrendingCountriesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422GetpolymarkettrendingcountriesGetPolymarketTrendingCountries` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PolymarketTrendingCountry` | `adanos_market_sentiment_api/models/polymarket_trending_country.py` |
| `GetPolymarketTrendingCountriesErrorBody` | `adanos_market_sentiment_api/errors/get_polymarket_trending_countries_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetpolymarkettrendingcountriesGetPolymarketTrendingCountries` | `adanos_market_sentiment_api/models/unions/response422_getpolymarkettrendingcountries_get_polymarket_trending_countries.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.polymarket_stocks.get_polymarket_trending_sectors

- **Route**: `GET /polymarket/stocks/v1/trending/sectors`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_polymarket_trending_sectors(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `list[PolymarketTrendingSector]`
- **Returns (raw)**: `ApiResult[list[PolymarketTrendingSector], GetPolymarketTrendingSectorsErrorBody]`
- **Error**: `GetPolymarketTrendingSectorsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422GetpolymarkettrendingsectorsGetPolymarketTrendingSectors` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PolymarketTrendingSector` | `adanos_market_sentiment_api/models/polymarket_trending_sector.py` |
| `GetPolymarketTrendingSectorsErrorBody` | `adanos_market_sentiment_api/errors/get_polymarket_trending_sectors_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetpolymarkettrendingsectorsGetPolymarketTrendingSectors` | `adanos_market_sentiment_api/models/unions/response422_getpolymarkettrendingsectors_get_polymarket_trending_sectors.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.polymarket_stocks.get_polymarket_trending_stocks

- **Route**: `GET /polymarket/stocks/v1/trending`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_polymarket_trending_stocks(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, type_: TypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `limit` — query · `offset` — query · `type_` — query `type`
- **Returns (parsed)**: `list[PolymarketTrendingStock]`
- **Returns (raw)**: `ApiResult[list[PolymarketTrendingStock], GetPolymarketTrendingStocksErrorBody]`
- **Error**: `GetPolymarketTrendingStocksErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422GetpolymarkettrendingstocksGetPolymarketTrendingStocks` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeOrStr` | `adanos_market_sentiment_api/models/enums/type.py` |
| `PolymarketTrendingStock` | `adanos_market_sentiment_api/models/polymarket_trending_stock.py` |
| `GetPolymarketTrendingStocksErrorBody` | `adanos_market_sentiment_api/errors/get_polymarket_trending_stocks_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetpolymarkettrendingstocksGetPolymarketTrendingStocks` | `adanos_market_sentiment_api/models/unions/response422_getpolymarkettrendingstocks_get_polymarket_trending_stocks.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.polymarket_stocks.search_polymarket_stocks

- **Route**: `GET /polymarket/stocks/v1/search`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def search_polymarket_stocks(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `q`
- **Params**: `q` — query · `limit` — query
- **Returns (parsed)**: `PolymarketSearchResponse`
- **Returns (raw)**: `ApiResult[PolymarketSearchResponse, SearchPolymarketStocksErrorBody]`
- **Error**: `SearchPolymarketStocksErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `Response422SearchpolymarketstocksSearchPolymarketStocks` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PolymarketSearchResponse` | `adanos_market_sentiment_api/models/polymarket_search_response.py` |
| `SearchPolymarketStocksErrorBody` | `adanos_market_sentiment_api/errors/search_polymarket_stocks_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `Response422SearchpolymarketstocksSearchPolymarketStocks` | `adanos_market_sentiment_api/models/unions/response422_searchpolymarketstocks_search_polymarket_stocks.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

