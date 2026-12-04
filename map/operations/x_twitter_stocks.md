<!-- Generated file — do not edit; regenerated with the SDK. -->

# XTwitterStocks — operations

Accessor: `client.x_twitter_stocks` · Source: `adanos_market_sentiment_api/apis/x_twitter_stocks.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.x_twitter_stocks.compare_x_stocks

- **Route**: `GET /x/stocks/v1/compare`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def compare_x_stocks(tickers: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tickers`
- **Params**: `tickers` — query · `from_` — query `from` · `to` — query
- **Returns (parsed)**: `XCompareResponse`
- **Returns (raw)**: `ApiResult[XCompareResponse, CompareXStocksErrorBody]`
- **Error**: `CompareXStocksErrorBody` — **Case A (typed)**
- **Error arms**: `CompareLimitError` [400] · `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422ComparexstocksCompareXStocks` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XCompareResponse` | `adanos_market_sentiment_api/models/x_compare_response.py` |
| `CompareXStocksErrorBody` | `adanos_market_sentiment_api/errors/compare_x_stocks_error.py` |
| `CompareLimitError` | `adanos_market_sentiment_api/models/compare_limit_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422ComparexstocksCompareXStocks` | `adanos_market_sentiment_api/models/unions/response422_comparexstocks_compare_x_stocks.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.x_twitter_stocks.get_x_market_sentiment

- **Route**: `GET /x/stocks/v1/market-sentiment`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_x_market_sentiment(*, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query
- **Returns (parsed)**: `XMarketSentimentResponse`
- **Returns (raw)**: `ApiResult[XMarketSentimentResponse, GetXMarketSentimentErrorBody]`
- **Error**: `GetXMarketSentimentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422GetxmarketsentimentGetXMarketSentiment` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XMarketSentimentResponse` | `adanos_market_sentiment_api/models/x_market_sentiment_response.py` |
| `GetXMarketSentimentErrorBody` | `adanos_market_sentiment_api/errors/get_x_market_sentiment_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetxmarketsentimentGetXMarketSentiment` | `adanos_market_sentiment_api/models/unions/response422_getxmarketsentiment_get_x_market_sentiment.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.x_twitter_stocks.get_x_stats

- **Route**: `GET /x/stocks/v1/stats`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_x_stats(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `XStatsResponse`
- **Returns (raw)**: `ApiResult[XStatsResponse, GetXStatsErrorBody]`
- **Error**: `GetXStatsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XStatsResponse` | `adanos_market_sentiment_api/models/x_stats_response.py` |
| `GetXStatsErrorBody` | `adanos_market_sentiment_api/errors/get_x_stats_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.x_twitter_stocks.get_x_stock_explanation

- **Route**: `GET /x/stocks/v1/stock/{ticker}/explain`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_x_stock_explanation(ticker: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ticker`
- **Params**: `ticker` — path
- **Returns (parsed)**: `StockExplanationResponse`
- **Returns (raw)**: `ApiResult[StockExplanationResponse, GetXStockExplanationErrorBody]`
- **Error**: `GetXStockExplanationErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 404, 504] · `HistoricalLimitError` [403] · `Response422GetxstockexplanationGetXStockExplanation` [422] · `RateLimitError` [429] · `Any` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StockExplanationResponse` | `adanos_market_sentiment_api/models/stock_explanation_response.py` |
| `GetXStockExplanationErrorBody` | `adanos_market_sentiment_api/errors/get_x_stock_explanation_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetxstockexplanationGetXStockExplanation` | `adanos_market_sentiment_api/models/unions/response422_getxstockexplanation_get_x_stock_explanation.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.x_twitter_stocks.get_x_stock_raw_mentions

- **Route**: `GET /x/stocks/v1/stock/{ticker}/mentions`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_x_stock_raw_mentions(ticker: str, *, from_: Date | None = None, to: Date | None = None, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ticker`
- **Params**: `ticker` — path · `from_` — query `from` · `to` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `XRawMentionsResponse`
- **Returns (raw)**: `ApiResult[XRawMentionsResponse, GetXStockRawMentionsErrorBody]`
- **Error**: `GetXStockRawMentionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422GetxstockrawmentionsGetXStockRawMentions` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XRawMentionsResponse` | `adanos_market_sentiment_api/models/x_raw_mentions_response.py` |
| `GetXStockRawMentionsErrorBody` | `adanos_market_sentiment_api/errors/get_x_stock_raw_mentions_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetxstockrawmentionsGetXStockRawMentions` | `adanos_market_sentiment_api/models/unions/response422_getxstockrawmentions_get_x_stock_raw_mentions.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.x_twitter_stocks.get_x_stock_sentiment

- **Route**: `GET /x/stocks/v1/stock/{ticker}`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_x_stock_sentiment(ticker: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ticker`
- **Params**: `ticker` — path · `from_` — query `from` · `to` — query
- **Returns (parsed)**: `XStockDetailResponse`
- **Returns (raw)**: `ApiResult[XStockDetailResponse, GetXStockSentimentErrorBody]`
- **Error**: `GetXStockSentimentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `UnsupportedAssetError` [404] · `Response422GetxstocksentimentGetXStockSentiment` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XStockDetailResponse` | `adanos_market_sentiment_api/models/x_stock_detail_response.py` |
| `GetXStockSentimentErrorBody` | `adanos_market_sentiment_api/errors/get_x_stock_sentiment_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `UnsupportedAssetError` | `adanos_market_sentiment_api/models/unsupported_asset_error.py` |
| `Response422GetxstocksentimentGetXStockSentiment` | `adanos_market_sentiment_api/models/unions/response422_getxstocksentiment_get_x_stock_sentiment.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.x_twitter_stocks.get_x_trending_countries

- **Route**: `GET /x/stocks/v1/trending/countries`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_x_trending_countries(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `list[XTrendingCountry]`
- **Returns (raw)**: `ApiResult[list[XTrendingCountry], GetXTrendingCountriesErrorBody]`
- **Error**: `GetXTrendingCountriesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422GetxtrendingcountriesGetXTrendingCountries` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XTrendingCountry` | `adanos_market_sentiment_api/models/x_trending_country.py` |
| `GetXTrendingCountriesErrorBody` | `adanos_market_sentiment_api/errors/get_x_trending_countries_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetxtrendingcountriesGetXTrendingCountries` | `adanos_market_sentiment_api/models/unions/response422_getxtrendingcountries_get_x_trending_countries.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.x_twitter_stocks.get_x_trending_sectors

- **Route**: `GET /x/stocks/v1/trending/sectors`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_x_trending_sectors(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `list[XTrendingSector]`
- **Returns (raw)**: `ApiResult[list[XTrendingSector], GetXTrendingSectorsErrorBody]`
- **Error**: `GetXTrendingSectorsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422GetxtrendingsectorsGetXTrendingSectors` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XTrendingSector` | `adanos_market_sentiment_api/models/x_trending_sector.py` |
| `GetXTrendingSectorsErrorBody` | `adanos_market_sentiment_api/errors/get_x_trending_sectors_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetxtrendingsectorsGetXTrendingSectors` | `adanos_market_sentiment_api/models/unions/response422_getxtrendingsectors_get_x_trending_sectors.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.x_twitter_stocks.get_x_trending_stocks

- **Route**: `GET /x/stocks/v1/trending`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_x_trending_stocks(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, type_: TypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `limit` — query · `offset` — query · `type_` — query `type`
- **Returns (parsed)**: `list[XTrendingStock]`
- **Returns (raw)**: `ApiResult[list[XTrendingStock], GetXTrendingStocksErrorBody]`
- **Error**: `GetXTrendingStocksErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422GetxtrendingstocksGetXTrendingStocks` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeOrStr` | `adanos_market_sentiment_api/models/enums/type.py` |
| `XTrendingStock` | `adanos_market_sentiment_api/models/x_trending_stock.py` |
| `GetXTrendingStocksErrorBody` | `adanos_market_sentiment_api/errors/get_x_trending_stocks_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetxtrendingstocksGetXTrendingStocks` | `adanos_market_sentiment_api/models/unions/response422_getxtrendingstocks_get_x_trending_stocks.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.x_twitter_stocks.search_x_stocks

- **Route**: `GET /x/stocks/v1/search`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def search_x_stocks(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `q`
- **Params**: `q` — query · `limit` — query
- **Returns (parsed)**: `XSearchResponse`
- **Returns (raw)**: `ApiResult[XSearchResponse, SearchXStocksErrorBody]`
- **Error**: `SearchXStocksErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `Response422SearchxstocksSearchXStocks` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XSearchResponse` | `adanos_market_sentiment_api/models/x_search_response.py` |
| `SearchXStocksErrorBody` | `adanos_market_sentiment_api/errors/search_x_stocks_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `Response422SearchxstocksSearchXStocks` | `adanos_market_sentiment_api/models/unions/response422_searchxstocks_search_x_stocks.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

