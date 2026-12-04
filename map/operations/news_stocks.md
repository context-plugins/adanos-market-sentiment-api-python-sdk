<!-- Generated file — do not edit; regenerated with the SDK. -->

# NewsStocks — operations

Accessor: `client.news_stocks` · Source: `adanos_market_sentiment_api/apis/news_stocks.py` · 19 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.news_stocks.compare_news_stocks

- **Route**: `GET /news/stocks/v1/compare`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def compare_news_stocks(tickers: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tickers`
- **Params**: `tickers` — query · `from_` — query `from` · `to` — query
- **Returns (parsed)**: `NewsCompareResponse`
- **Returns (raw)**: `ApiResult[NewsCompareResponse, CompareNewsStocksErrorBody]`
- **Error**: `CompareNewsStocksErrorBody` — **Case A (typed)**
- **Error arms**: `CompareLimitError` [400] · `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422ComparenewsstocksCompareNewsStocks` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NewsCompareResponse` | `adanos_market_sentiment_api/models/news_compare_response.py` |
| `CompareNewsStocksErrorBody` | `adanos_market_sentiment_api/errors/compare_news_stocks_error.py` |
| `CompareLimitError` | `adanos_market_sentiment_api/models/compare_limit_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422ComparenewsstocksCompareNewsStocks` | `adanos_market_sentiment_api/models/unions/response422_comparenewsstocks_compare_news_stocks.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.news_stocks.compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api

- **Route**: `GET /compare`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(tickers: str, *, from_: Date | None = None, to: Date | None = None, days: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tickers`
- **Params**: `tickers` — query · `from_` — query `from` · `to` — query · `days` — query
- **Returns (parsed)**: `NewsCompareResponse`
- **Returns (raw)**: `ApiResult[NewsCompareResponse, CompareNewsStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody]`
- **Error**: `CompareNewsStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody` — **Case A (typed)**
- **Error arms**: `CompareLimitError` [400] · `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422ComparenewsstocksCompareNewsStocks` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NewsCompareResponse` | `adanos_market_sentiment_api/models/news_compare_response.py` |
| `CompareNewsStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody` | `adanos_market_sentiment_api/errors/compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api_error.py` |
| `CompareLimitError` | `adanos_market_sentiment_api/models/compare_limit_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422ComparenewsstocksCompareNewsStocks` | `adanos_market_sentiment_api/models/unions/response422_comparenewsstocks_compare_news_stocks.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.news_stocks.get_news_market_sentiment

- **Route**: `GET /news/stocks/v1/market-sentiment`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_news_market_sentiment(*, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query
- **Returns (parsed)**: `NewsMarketSentimentResponse`
- **Returns (raw)**: `ApiResult[NewsMarketSentimentResponse, GetNewsMarketSentimentErrorBody]`
- **Error**: `GetNewsMarketSentimentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422GetnewsmarketsentimentGetNewsMarketSentiment` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NewsMarketSentimentResponse` | `adanos_market_sentiment_api/models/news_market_sentiment_response.py` |
| `GetNewsMarketSentimentErrorBody` | `adanos_market_sentiment_api/errors/get_news_market_sentiment_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetnewsmarketsentimentGetNewsMarketSentiment` | `adanos_market_sentiment_api/models/unions/response422_getnewsmarketsentiment_get_news_market_sentiment.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.news_stocks.get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api

- **Route**: `GET /market-sentiment`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(*, from_: Date | None = None, to: Date | None = None, days: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `days` — query
- **Returns (parsed)**: `NewsMarketSentimentResponse`
- **Returns (raw)**: `ApiResult[NewsMarketSentimentResponse, GetNewsMarketSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody]`
- **Error**: `GetNewsMarketSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422GetnewsmarketsentimentGetNewsMarketSentiment` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NewsMarketSentimentResponse` | `adanos_market_sentiment_api/models/news_market_sentiment_response.py` |
| `GetNewsMarketSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody` | `adanos_market_sentiment_api/errors/get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetnewsmarketsentimentGetNewsMarketSentiment` | `adanos_market_sentiment_api/models/unions/response422_getnewsmarketsentiment_get_news_market_sentiment.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.news_stocks.get_news_stats

- **Route**: `GET /news/stocks/v1/stats`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_news_stats(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `NewsStatsResponse`
- **Returns (raw)**: `ApiResult[NewsStatsResponse, GetNewsStatsErrorBody]`
- **Error**: `GetNewsStatsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HttpValidationError` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NewsStatsResponse` | `adanos_market_sentiment_api/models/news_stats_response.py` |
| `GetNewsStatsErrorBody` | `adanos_market_sentiment_api/errors/get_news_stats_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HttpValidationError` | `adanos_market_sentiment_api/models/http_validation_error.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.news_stocks.get_news_stock_explanation

- **Route**: `GET /news/stocks/v1/stock/{ticker}/explain`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_news_stock_explanation(ticker: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ticker`
- **Params**: `ticker` — path
- **Returns (parsed)**: `StockExplanationResponse`
- **Returns (raw)**: `ApiResult[StockExplanationResponse, GetNewsStockExplanationErrorBody]`
- **Error**: `GetNewsStockExplanationErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 404, 504] · `HistoricalLimitError` [403] · `Response422GetnewsstockexplanationGetNewsStockExplanation` [422] · `RateLimitError` [429] · `Any` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StockExplanationResponse` | `adanos_market_sentiment_api/models/stock_explanation_response.py` |
| `GetNewsStockExplanationErrorBody` | `adanos_market_sentiment_api/errors/get_news_stock_explanation_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetnewsstockexplanationGetNewsStockExplanation` | `adanos_market_sentiment_api/models/unions/response422_getnewsstockexplanation_get_news_stock_explanation.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.news_stocks.get_news_stock_explanation1

- **Route**: `GET /stock/{ticker}/explain`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_news_stock_explanation1(ticker: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ticker`
- **Params**: `ticker` — path
- **Returns (parsed)**: `StockExplanationResponse`
- **Returns (raw)**: `ApiResult[StockExplanationResponse, GetNewsStockExplanation1ErrorBody]`
- **Error**: `GetNewsStockExplanation1ErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 404, 504] · `HistoricalLimitError` [403] · `Response422GetnewsstockexplanationGetNewsStockExplanation` [422] · `RateLimitError` [429] · `Any` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StockExplanationResponse` | `adanos_market_sentiment_api/models/stock_explanation_response.py` |
| `GetNewsStockExplanation1ErrorBody` | `adanos_market_sentiment_api/errors/get_news_stock_explanation1_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetnewsstockexplanationGetNewsStockExplanation` | `adanos_market_sentiment_api/models/unions/response422_getnewsstockexplanation_get_news_stock_explanation.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.news_stocks.get_news_stock_mentions

- **Route**: `GET /news/stocks/v1/stock/{ticker}/mentions`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_news_stock_mentions(ticker: str, *, from_: Date | None = None, to: Date | None = None, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ticker`
- **Params**: `ticker` — path · `from_` — query `from` · `to` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `NewsRawMentionsResponse`
- **Returns (raw)**: `ApiResult[NewsRawMentionsResponse, GetNewsStockMentionsErrorBody]`
- **Error**: `GetNewsStockMentionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `UnsupportedAssetError` [404] · `Response422GetnewsstockmentionsGetNewsStockMentions` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NewsRawMentionsResponse` | `adanos_market_sentiment_api/models/news_raw_mentions_response.py` |
| `GetNewsStockMentionsErrorBody` | `adanos_market_sentiment_api/errors/get_news_stock_mentions_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `UnsupportedAssetError` | `adanos_market_sentiment_api/models/unsupported_asset_error.py` |
| `Response422GetnewsstockmentionsGetNewsStockMentions` | `adanos_market_sentiment_api/models/unions/response422_getnewsstockmentions_get_news_stock_mentions.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.news_stocks.get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api

- **Route**: `GET /stock/{ticker}/mentions`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api(ticker: str, *, from_: Date | None = None, to: Date | None = None, days: int | None = None, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ticker`
- **Params**: `ticker` — path · `from_` — query `from` · `to` — query · `days` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `NewsRawMentionsResponse`
- **Returns (raw)**: `ApiResult[NewsRawMentionsResponse, GetNewsStockMentionsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody]`
- **Error**: `GetNewsStockMentionsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422GetnewsstockmentionsGetNewsStockMentions` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NewsRawMentionsResponse` | `adanos_market_sentiment_api/models/news_raw_mentions_response.py` |
| `GetNewsStockMentionsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody` | `adanos_market_sentiment_api/errors/get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetnewsstockmentionsGetNewsStockMentions` | `adanos_market_sentiment_api/models/unions/response422_getnewsstockmentions_get_news_stock_mentions.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.news_stocks.get_news_stock_sentiment

- **Route**: `GET /news/stocks/v1/stock/{ticker}`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_news_stock_sentiment(ticker: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ticker`
- **Params**: `ticker` — path · `from_` — query `from` · `to` — query
- **Returns (parsed)**: `NewsStockSentiment`
- **Returns (raw)**: `ApiResult[NewsStockSentiment, GetNewsStockSentimentErrorBody]`
- **Error**: `GetNewsStockSentimentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `UnsupportedAssetError` [404] · `Response422GetnewsstocksentimentGetNewsStockSentiment` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NewsStockSentiment` | `adanos_market_sentiment_api/models/news_stock_sentiment.py` |
| `GetNewsStockSentimentErrorBody` | `adanos_market_sentiment_api/errors/get_news_stock_sentiment_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `UnsupportedAssetError` | `adanos_market_sentiment_api/models/unsupported_asset_error.py` |
| `Response422GetnewsstocksentimentGetNewsStockSentiment` | `adanos_market_sentiment_api/models/unions/response422_getnewsstocksentiment_get_news_stock_sentiment.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.news_stocks.get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api

- **Route**: `GET /stock/{ticker}`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(ticker: str, *, from_: Date | None = None, to: Date | None = None, days: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ticker`
- **Params**: `ticker` — path · `from_` — query `from` · `to` — query · `days` — query
- **Returns (parsed)**: `NewsStockSentiment`
- **Returns (raw)**: `ApiResult[NewsStockSentiment, GetNewsStockSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody]`
- **Error**: `GetNewsStockSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `UnsupportedAssetError` [404] · `Response422GetnewsstocksentimentGetNewsStockSentiment` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NewsStockSentiment` | `adanos_market_sentiment_api/models/news_stock_sentiment.py` |
| `GetNewsStockSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody` | `adanos_market_sentiment_api/errors/get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `UnsupportedAssetError` | `adanos_market_sentiment_api/models/unsupported_asset_error.py` |
| `Response422GetnewsstocksentimentGetNewsStockSentiment` | `adanos_market_sentiment_api/models/unions/response422_getnewsstocksentiment_get_news_stock_sentiment.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.news_stocks.get_news_trending_countries

- **Route**: `GET /news/stocks/v1/trending/countries`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_news_trending_countries(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, source: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `limit` — query · `offset` — query · `source` — query
- **Returns (parsed)**: `list[NewsTrendingCountry]`
- **Returns (raw)**: `ApiResult[list[NewsTrendingCountry], GetNewsTrendingCountriesErrorBody]`
- **Error**: `GetNewsTrendingCountriesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Any` [404] · `Response422GetnewstrendingcountriesGetNewsTrendingCountries` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NewsTrendingCountry` | `adanos_market_sentiment_api/models/news_trending_country.py` |
| `GetNewsTrendingCountriesErrorBody` | `adanos_market_sentiment_api/errors/get_news_trending_countries_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetnewstrendingcountriesGetNewsTrendingCountries` | `adanos_market_sentiment_api/models/unions/response422_getnewstrendingcountries_get_news_trending_countries.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.news_stocks.get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api

- **Route**: `GET /trending/countries`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api(*, from_: Date | None = None, to: Date | None = None, days: int | None = None, limit: int | None = 20, offset: int | None = 0, source: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `days` — query · `limit` — query · `offset` — query · `source` — query
- **Returns (parsed)**: `list[NewsTrendingCountry]`
- **Returns (raw)**: `ApiResult[list[NewsTrendingCountry], GetNewsTrendingCountriesAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody]`
- **Error**: `GetNewsTrendingCountriesAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Any` [404] · `Response422GetnewstrendingcountriesGetNewsTrendingCountries` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NewsTrendingCountry` | `adanos_market_sentiment_api/models/news_trending_country.py` |
| `GetNewsTrendingCountriesAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody` | `adanos_market_sentiment_api/errors/get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetnewstrendingcountriesGetNewsTrendingCountries` | `adanos_market_sentiment_api/models/unions/response422_getnewstrendingcountries_get_news_trending_countries.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.news_stocks.get_news_trending_sectors

- **Route**: `GET /news/stocks/v1/trending/sectors`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_news_trending_sectors(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, source: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `limit` — query · `offset` — query · `source` — query
- **Returns (parsed)**: `list[NewsTrendingSector]`
- **Returns (raw)**: `ApiResult[list[NewsTrendingSector], GetNewsTrendingSectorsErrorBody]`
- **Error**: `GetNewsTrendingSectorsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Any` [404] · `Response422GetnewstrendingsectorsGetNewsTrendingSectors` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NewsTrendingSector` | `adanos_market_sentiment_api/models/news_trending_sector.py` |
| `GetNewsTrendingSectorsErrorBody` | `adanos_market_sentiment_api/errors/get_news_trending_sectors_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetnewstrendingsectorsGetNewsTrendingSectors` | `adanos_market_sentiment_api/models/unions/response422_getnewstrendingsectors_get_news_trending_sectors.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.news_stocks.get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api

- **Route**: `GET /trending/sectors`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api(*, from_: Date | None = None, to: Date | None = None, days: int | None = None, limit: int | None = 20, offset: int | None = 0, source: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `days` — query · `limit` — query · `offset` — query · `source` — query
- **Returns (parsed)**: `list[NewsTrendingSector]`
- **Returns (raw)**: `ApiResult[list[NewsTrendingSector], GetNewsTrendingSectorsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody]`
- **Error**: `GetNewsTrendingSectorsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Any` [404] · `Response422GetnewstrendingsectorsGetNewsTrendingSectors` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NewsTrendingSector` | `adanos_market_sentiment_api/models/news_trending_sector.py` |
| `GetNewsTrendingSectorsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody` | `adanos_market_sentiment_api/errors/get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetnewstrendingsectorsGetNewsTrendingSectors` | `adanos_market_sentiment_api/models/unions/response422_getnewstrendingsectors_get_news_trending_sectors.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.news_stocks.get_news_trending_stocks

- **Route**: `GET /news/stocks/v1/trending`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_news_trending_stocks(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, type_: TypeOrStr | None = None, source: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `limit` — query · `offset` — query · `type_` — query `type` · `source` — query
- **Returns (parsed)**: `list[NewsTrendingStock]`
- **Returns (raw)**: `ApiResult[list[NewsTrendingStock], GetNewsTrendingStocksErrorBody]`
- **Error**: `GetNewsTrendingStocksErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Any` [404] · `Response422GetnewstrendingstocksGetNewsTrendingStocks` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeOrStr` | `adanos_market_sentiment_api/models/enums/type.py` |
| `NewsTrendingStock` | `adanos_market_sentiment_api/models/news_trending_stock.py` |
| `GetNewsTrendingStocksErrorBody` | `adanos_market_sentiment_api/errors/get_news_trending_stocks_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetnewstrendingstocksGetNewsTrendingStocks` | `adanos_market_sentiment_api/models/unions/response422_getnewstrendingstocks_get_news_trending_stocks.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.news_stocks.get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api

- **Route**: `GET /trending`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(*, from_: Date | None = None, to: Date | None = None, days: int | None = None, limit: int | None = 20, offset: int | None = 0, type_: TypeGetNewsTrendingStocksOrStr | None = None, source: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `days` — query · `limit` — query · `offset` — query · `type_` — query `type` · `source` — query
- **Returns (parsed)**: `list[NewsTrendingStock]`
- **Returns (raw)**: `ApiResult[list[NewsTrendingStock], GetNewsTrendingStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody]`
- **Error**: `GetNewsTrendingStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Any` [404] · `Response422GetnewstrendingstocksGetNewsTrendingStocks` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeGetNewsTrendingStocksOrStr` | `adanos_market_sentiment_api/models/enums/type_get_news_trending_stocks.py` |
| `NewsTrendingStock` | `adanos_market_sentiment_api/models/news_trending_stock.py` |
| `GetNewsTrendingStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody` | `adanos_market_sentiment_api/errors/get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetnewstrendingstocksGetNewsTrendingStocks` | `adanos_market_sentiment_api/models/unions/response422_getnewstrendingstocks_get_news_trending_stocks.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.news_stocks.search_news_stocks

- **Route**: `GET /news/stocks/v1/search`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def search_news_stocks(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `q`
- **Params**: `q` — query · `limit` — query
- **Returns (parsed)**: `NewsSearchResponse`
- **Returns (raw)**: `ApiResult[NewsSearchResponse, SearchNewsStocksErrorBody]`
- **Error**: `SearchNewsStocksErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `Response422SearchnewsstocksSearchNewsStocks` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NewsSearchResponse` | `adanos_market_sentiment_api/models/news_search_response.py` |
| `SearchNewsStocksErrorBody` | `adanos_market_sentiment_api/errors/search_news_stocks_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `Response422SearchnewsstocksSearchNewsStocks` | `adanos_market_sentiment_api/models/unions/response422_searchnewsstocks_search_news_stocks.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.news_stocks.search_news_stocks1

- **Route**: `GET /search`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def search_news_stocks1(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `q`
- **Params**: `q` — query · `limit` — query
- **Returns (parsed)**: `NewsSearchResponse`
- **Returns (raw)**: `ApiResult[NewsSearchResponse, SearchNewsStocks1ErrorBody]`
- **Error**: `SearchNewsStocks1ErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `Response422SearchnewsstocksSearchNewsStocks` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NewsSearchResponse` | `adanos_market_sentiment_api/models/news_search_response.py` |
| `SearchNewsStocks1ErrorBody` | `adanos_market_sentiment_api/errors/search_news_stocks1_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `Response422SearchnewsstocksSearchNewsStocks` | `adanos_market_sentiment_api/models/unions/response422_searchnewsstocks_search_news_stocks.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

