<!-- Generated file — do not edit; regenerated with the SDK. -->

# RedditStocks — operations

Accessor: `client.reddit_stocks` · Source: `adanos_market_sentiment_api/apis/reddit_stocks.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.reddit_stocks.compare_stocks

- **Route**: `GET /reddit/stocks/v1/compare`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def compare_stocks(tickers: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tickers`
- **Params**: `tickers` — query · `from_` — query `from` · `to` — query
- **Returns (parsed)**: `CompareResponse`
- **Returns (raw)**: `ApiResult[CompareResponse, CompareStocksErrorBody]`
- **Error**: `CompareStocksErrorBody` — **Case A (typed)**
- **Error arms**: `CompareLimitError` [400] · `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422ComparestocksCompareStocks` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CompareResponse` | `adanos_market_sentiment_api/models/compare_response.py` |
| `CompareStocksErrorBody` | `adanos_market_sentiment_api/errors/compare_stocks_error.py` |
| `CompareLimitError` | `adanos_market_sentiment_api/models/compare_limit_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422ComparestocksCompareStocks` | `adanos_market_sentiment_api/models/unions/response422_comparestocks_compare_stocks.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_stocks.get_reddit_market_sentiment

- **Route**: `GET /reddit/stocks/v1/market-sentiment`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_reddit_market_sentiment(*, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query
- **Returns (parsed)**: `RedditMarketSentimentResponse`
- **Returns (raw)**: `ApiResult[RedditMarketSentimentResponse, GetRedditMarketSentimentErrorBody]`
- **Error**: `GetRedditMarketSentimentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422GetredditmarketsentimentGetRedditMarketSentiment` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RedditMarketSentimentResponse` | `adanos_market_sentiment_api/models/reddit_market_sentiment_response.py` |
| `GetRedditMarketSentimentErrorBody` | `adanos_market_sentiment_api/errors/get_reddit_market_sentiment_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetredditmarketsentimentGetRedditMarketSentiment` | `adanos_market_sentiment_api/models/unions/response422_getredditmarketsentiment_get_reddit_market_sentiment.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_stocks.get_stats

- **Route**: `GET /reddit/stocks/v1/stats`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_stats(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `RedditStatsResponse`
- **Returns (raw)**: `ApiResult[RedditStatsResponse, GetStatsErrorBody]`
- **Error**: `GetStatsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RedditStatsResponse` | `adanos_market_sentiment_api/models/reddit_stats_response.py` |
| `GetStatsErrorBody` | `adanos_market_sentiment_api/errors/get_stats_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_stocks.get_stock_explanation

- **Route**: `GET /reddit/stocks/v1/stock/{ticker}/explain`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_stock_explanation(ticker: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ticker`
- **Params**: `ticker` — path
- **Returns (parsed)**: `StockExplanationResponse`
- **Returns (raw)**: `ApiResult[StockExplanationResponse, GetStockExplanationErrorBody]`
- **Error**: `GetStockExplanationErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 404, 504] · `HistoricalLimitError` [403] · `Response422GetstockexplanationGetStockExplanation` [422] · `RateLimitError` [429] · `Any` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StockExplanationResponse` | `adanos_market_sentiment_api/models/stock_explanation_response.py` |
| `GetStockExplanationErrorBody` | `adanos_market_sentiment_api/errors/get_stock_explanation_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetstockexplanationGetStockExplanation` | `adanos_market_sentiment_api/models/unions/response422_getstockexplanation_get_stock_explanation.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_stocks.get_stock_raw_mentions

- **Route**: `GET /reddit/stocks/v1/stock/{ticker}/mentions`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_stock_raw_mentions(ticker: str, *, from_: Date | None = None, to: Date | None = None, limit: int | None = 50, offset: int | None = 0, include_inherited: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ticker`
- **Params**: `ticker` — path · `from_` — query `from` · `to` — query · `limit` — query · `offset` — query · `include_inherited` — query
- **Returns (parsed)**: `RedditRawMentionsResponse`
- **Returns (raw)**: `ApiResult[RedditRawMentionsResponse, GetStockRawMentionsErrorBody]`
- **Error**: `GetStockRawMentionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422GetstockrawmentionsGetStockRawMentions` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RedditRawMentionsResponse` | `adanos_market_sentiment_api/models/reddit_raw_mentions_response.py` |
| `GetStockRawMentionsErrorBody` | `adanos_market_sentiment_api/errors/get_stock_raw_mentions_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetstockrawmentionsGetStockRawMentions` | `adanos_market_sentiment_api/models/unions/response422_getstockrawmentions_get_stock_raw_mentions.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_stocks.get_stock_sentiment

- **Route**: `GET /reddit/stocks/v1/stock/{ticker}`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_stock_sentiment(ticker: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ticker`
- **Params**: `ticker` — path · `from_` — query `from` · `to` — query
- **Returns (parsed)**: `StockSentiment`
- **Returns (raw)**: `ApiResult[StockSentiment, GetStockSentimentErrorBody]`
- **Error**: `GetStockSentimentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `UnsupportedAssetError` [404] · `Response422GetstocksentimentGetStockSentiment` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StockSentiment` | `adanos_market_sentiment_api/models/stock_sentiment.py` |
| `GetStockSentimentErrorBody` | `adanos_market_sentiment_api/errors/get_stock_sentiment_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `UnsupportedAssetError` | `adanos_market_sentiment_api/models/unsupported_asset_error.py` |
| `Response422GetstocksentimentGetStockSentiment` | `adanos_market_sentiment_api/models/unions/response422_getstocksentiment_get_stock_sentiment.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_stocks.get_trending_countries

- **Route**: `GET /reddit/stocks/v1/trending/countries`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_trending_countries(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `list[TrendingCountry]`
- **Returns (raw)**: `ApiResult[list[TrendingCountry], GetTrendingCountriesErrorBody]`
- **Error**: `GetTrendingCountriesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Any` [404] · `Response422GettrendingcountriesGetTrendingCountries` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrendingCountry` | `adanos_market_sentiment_api/models/trending_country.py` |
| `GetTrendingCountriesErrorBody` | `adanos_market_sentiment_api/errors/get_trending_countries_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GettrendingcountriesGetTrendingCountries` | `adanos_market_sentiment_api/models/unions/response422_gettrendingcountries_get_trending_countries.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_stocks.get_trending_sectors

- **Route**: `GET /reddit/stocks/v1/trending/sectors`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_trending_sectors(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `list[TrendingSector]`
- **Returns (raw)**: `ApiResult[list[TrendingSector], GetTrendingSectorsErrorBody]`
- **Error**: `GetTrendingSectorsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Any` [404] · `Response422GettrendingsectorsGetTrendingSectors` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrendingSector` | `adanos_market_sentiment_api/models/trending_sector.py` |
| `GetTrendingSectorsErrorBody` | `adanos_market_sentiment_api/errors/get_trending_sectors_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GettrendingsectorsGetTrendingSectors` | `adanos_market_sentiment_api/models/unions/response422_gettrendingsectors_get_trending_sectors.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_stocks.get_trending_stocks

- **Route**: `GET /reddit/stocks/v1/trending`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_trending_stocks(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, type_: TypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `limit` — query · `offset` — query · `type_` — query `type`
- **Returns (parsed)**: `list[TrendingStock]`
- **Returns (raw)**: `ApiResult[list[TrendingStock], GetTrendingStocksErrorBody]`
- **Error**: `GetTrendingStocksErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Any` [404] · `Response422GettrendingstocksGetTrendingStocks` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeOrStr` | `adanos_market_sentiment_api/models/enums/type.py` |
| `TrendingStock` | `adanos_market_sentiment_api/models/trending_stock.py` |
| `GetTrendingStocksErrorBody` | `adanos_market_sentiment_api/errors/get_trending_stocks_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GettrendingstocksGetTrendingStocks` | `adanos_market_sentiment_api/models/unions/response422_gettrendingstocks_get_trending_stocks.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_stocks.search_stocks

- **Route**: `GET /reddit/stocks/v1/search`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def search_stocks(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `q`
- **Params**: `q` — query · `limit` — query
- **Returns (parsed)**: `SearchResponse`
- **Returns (raw)**: `ApiResult[SearchResponse, SearchStocksErrorBody]`
- **Error**: `SearchStocksErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `Response422SearchstocksSearchStocks` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchResponse` | `adanos_market_sentiment_api/models/search_response.py` |
| `SearchStocksErrorBody` | `adanos_market_sentiment_api/errors/search_stocks_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `Response422SearchstocksSearchStocks` | `adanos_market_sentiment_api/models/unions/response422_searchstocks_search_stocks.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

