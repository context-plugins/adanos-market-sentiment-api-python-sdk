<!-- Generated file — do not edit; regenerated with the SDK. -->

# RedditCrypto — operations

Accessor: `client.reddit_crypto` · Source: `adanos_market_sentiment_api/apis/reddit_crypto.py` · 13 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.reddit_crypto.compare_reddit_crypto_tokens

- **Route**: `GET /reddit/crypto/v1/compare`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def compare_reddit_crypto_tokens(symbols: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbols`
- **Params**: `symbols` — query · `from_` — query `from` · `to` — query
- **Returns (parsed)**: `CryptoCompareResponse`
- **Returns (raw)**: `ApiResult[CryptoCompareResponse, CompareRedditCryptoTokensErrorBody]`
- **Error**: `CompareRedditCryptoTokensErrorBody` — **Case A (typed)**
- **Error arms**: `CompareLimitError` [400] · `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422CompareredditcryptotokensCompareRedditCryptoTokens` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CryptoCompareResponse` | `adanos_market_sentiment_api/models/crypto_compare_response.py` |
| `CompareRedditCryptoTokensErrorBody` | `adanos_market_sentiment_api/errors/compare_reddit_crypto_tokens_error.py` |
| `CompareLimitError` | `adanos_market_sentiment_api/models/compare_limit_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422CompareredditcryptotokensCompareRedditCryptoTokens` | `adanos_market_sentiment_api/models/unions/response422_compareredditcryptotokens_compare_reddit_crypto_tokens.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_crypto.compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api

- **Route**: `GET /compare`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api(symbols: str, *, from_: Date | None = None, to: Date | None = None, days: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbols`
- **Params**: `symbols` — query · `from_` — query `from` · `to` — query · `days` — query
- **Returns (parsed)**: `CryptoCompareResponse`
- **Returns (raw)**: `ApiResult[CryptoCompareResponse, CompareRedditCryptoTokensAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody]`
- **Error**: `CompareRedditCryptoTokensAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody` — **Case A (typed)**
- **Error arms**: `CompareLimitError` [400] · `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422CompareredditcryptotokensCompareRedditCryptoTokens` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CryptoCompareResponse` | `adanos_market_sentiment_api/models/crypto_compare_response.py` |
| `CompareRedditCryptoTokensAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody` | `adanos_market_sentiment_api/errors/compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py` |
| `CompareLimitError` | `adanos_market_sentiment_api/models/compare_limit_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422CompareredditcryptotokensCompareRedditCryptoTokens` | `adanos_market_sentiment_api/models/unions/response422_compareredditcryptotokens_compare_reddit_crypto_tokens.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_crypto.get_reddit_crypto_market_sentiment

- **Route**: `GET /reddit/crypto/v1/market-sentiment`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_reddit_crypto_market_sentiment(*, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query
- **Returns (parsed)**: `CryptoMarketSentimentResponse`
- **Returns (raw)**: `ApiResult[CryptoMarketSentimentResponse, GetRedditCryptoMarketSentimentErrorBody]`
- **Error**: `GetRedditCryptoMarketSentimentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422GetredditcryptomarketsentimentGetRedditCryptoMarketSentiment` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CryptoMarketSentimentResponse` | `adanos_market_sentiment_api/models/crypto_market_sentiment_response.py` |
| `GetRedditCryptoMarketSentimentErrorBody` | `adanos_market_sentiment_api/errors/get_reddit_crypto_market_sentiment_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetredditcryptomarketsentimentGetRedditCryptoMarketSentiment` | `adanos_market_sentiment_api/models/unions/response422_getredditcryptomarketsentiment_get_reddit_crypto_market_sentiment.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_crypto.get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api

- **Route**: `GET /market-sentiment`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api(*, from_: Date | None = None, to: Date | None = None, days: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `days` — query
- **Returns (parsed)**: `CryptoMarketSentimentResponse`
- **Returns (raw)**: `ApiResult[CryptoMarketSentimentResponse, GetRedditCryptoMarketSentimentAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody]`
- **Error**: `GetRedditCryptoMarketSentimentAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422GetredditcryptomarketsentimentGetRedditCryptoMarketSentiment` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CryptoMarketSentimentResponse` | `adanos_market_sentiment_api/models/crypto_market_sentiment_response.py` |
| `GetRedditCryptoMarketSentimentAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody` | `adanos_market_sentiment_api/errors/get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetredditcryptomarketsentimentGetRedditCryptoMarketSentiment` | `adanos_market_sentiment_api/models/unions/response422_getredditcryptomarketsentiment_get_reddit_crypto_market_sentiment.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_crypto.get_reddit_crypto_stats

- **Route**: `GET /reddit/crypto/v1/stats`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_reddit_crypto_stats(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `CryptoStatsResponse`
- **Returns (raw)**: `ApiResult[CryptoStatsResponse, GetRedditCryptoStatsErrorBody]`
- **Error**: `GetRedditCryptoStatsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CryptoStatsResponse` | `adanos_market_sentiment_api/models/crypto_stats_response.py` |
| `GetRedditCryptoStatsErrorBody` | `adanos_market_sentiment_api/errors/get_reddit_crypto_stats_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_crypto.get_reddit_crypto_token

- **Route**: `GET /reddit/crypto/v1/token/{symbol}`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_reddit_crypto_token(symbol: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `from_` — query `from` · `to` — query
- **Returns (parsed)**: `CryptoTokenSentiment`
- **Returns (raw)**: `ApiResult[CryptoTokenSentiment, GetRedditCryptoTokenErrorBody]`
- **Error**: `GetRedditCryptoTokenErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `UnsupportedAssetError` [404] · `Response422GetredditcryptotokenGetRedditCryptoToken` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CryptoTokenSentiment` | `adanos_market_sentiment_api/models/crypto_token_sentiment.py` |
| `GetRedditCryptoTokenErrorBody` | `adanos_market_sentiment_api/errors/get_reddit_crypto_token_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `UnsupportedAssetError` | `adanos_market_sentiment_api/models/unsupported_asset_error.py` |
| `Response422GetredditcryptotokenGetRedditCryptoToken` | `adanos_market_sentiment_api/models/unions/response422_getredditcryptotoken_get_reddit_crypto_token.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_crypto.get_reddit_crypto_token_mentions

- **Route**: `GET /reddit/crypto/v1/token/{symbol}/mentions`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_reddit_crypto_token_mentions(symbol: str, *, from_: Date | None = None, to: Date | None = None, limit: int | None = 50, offset: int | None = 0, include_inherited: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `from_` — query `from` · `to` — query · `limit` — query · `offset` — query · `include_inherited` — query
- **Returns (parsed)**: `CryptoRawMentionsResponse`
- **Returns (raw)**: `ApiResult[CryptoRawMentionsResponse, GetRedditCryptoTokenMentionsErrorBody]`
- **Error**: `GetRedditCryptoTokenMentionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422GetredditcryptotokenmentionsGetRedditCryptoTokenMentions` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CryptoRawMentionsResponse` | `adanos_market_sentiment_api/models/crypto_raw_mentions_response.py` |
| `GetRedditCryptoTokenMentionsErrorBody` | `adanos_market_sentiment_api/errors/get_reddit_crypto_token_mentions_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetredditcryptotokenmentionsGetRedditCryptoTokenMentions` | `adanos_market_sentiment_api/models/unions/response422_getredditcryptotokenmentions_get_reddit_crypto_token_mentions.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_crypto.get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api

- **Route**: `GET /token/{symbol}/mentions`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api(symbol: str, *, from_: Date | None = None, to: Date | None = None, days: int | None = None, limit: int | None = 50, offset: int | None = 0, include_inherited: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `from_` — query `from` · `to` — query · `days` — query · `limit` — query · `offset` — query · `include_inherited` — query
- **Returns (parsed)**: `CryptoRawMentionsResponse`
- **Returns (raw)**: `ApiResult[CryptoRawMentionsResponse, GetRedditCryptoTokenMentionsAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody]`
- **Error**: `GetRedditCryptoTokenMentionsAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Response422GetredditcryptotokenmentionsGetRedditCryptoTokenMentions` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CryptoRawMentionsResponse` | `adanos_market_sentiment_api/models/crypto_raw_mentions_response.py` |
| `GetRedditCryptoTokenMentionsAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody` | `adanos_market_sentiment_api/errors/get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetredditcryptotokenmentionsGetRedditCryptoTokenMentions` | `adanos_market_sentiment_api/models/unions/response422_getredditcryptotokenmentions_get_reddit_crypto_token_mentions.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_crypto.get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api

- **Route**: `GET /token/{symbol}`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api(symbol: str, *, from_: Date | None = None, to: Date | None = None, days: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `from_` — query `from` · `to` — query · `days` — query
- **Returns (parsed)**: `CryptoTokenSentiment`
- **Returns (raw)**: `ApiResult[CryptoTokenSentiment, GetRedditCryptoTokenAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody]`
- **Error**: `GetRedditCryptoTokenAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `UnsupportedAssetError` [404] · `Response422GetredditcryptotokenGetRedditCryptoToken` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CryptoTokenSentiment` | `adanos_market_sentiment_api/models/crypto_token_sentiment.py` |
| `GetRedditCryptoTokenAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody` | `adanos_market_sentiment_api/errors/get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `UnsupportedAssetError` | `adanos_market_sentiment_api/models/unsupported_asset_error.py` |
| `Response422GetredditcryptotokenGetRedditCryptoToken` | `adanos_market_sentiment_api/models/unions/response422_getredditcryptotoken_get_reddit_crypto_token.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_crypto.get_reddit_crypto_trending

- **Route**: `GET /reddit/crypto/v1/trending`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_reddit_crypto_trending(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `list[CryptoTrendingToken]`
- **Returns (raw)**: `ApiResult[list[CryptoTrendingToken], GetRedditCryptoTrendingErrorBody]`
- **Error**: `GetRedditCryptoTrendingErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Any` [404] · `Response422GetredditcryptotrendingGetRedditCryptoTrending` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CryptoTrendingToken` | `adanos_market_sentiment_api/models/crypto_trending_token.py` |
| `GetRedditCryptoTrendingErrorBody` | `adanos_market_sentiment_api/errors/get_reddit_crypto_trending_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetredditcryptotrendingGetRedditCryptoTrending` | `adanos_market_sentiment_api/models/unions/response422_getredditcryptotrending_get_reddit_crypto_trending.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_crypto.get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api

- **Route**: `GET /trending`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api(*, from_: Date | None = None, to: Date | None = None, days: int | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `days` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `list[CryptoTrendingToken]`
- **Returns (raw)**: `ApiResult[list[CryptoTrendingToken], GetRedditCryptoTrendingAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody]`
- **Error**: `GetRedditCryptoTrendingAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `HistoricalLimitError` [403] · `Any` [404] · `Response422GetredditcryptotrendingGetRedditCryptoTrending` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CryptoTrendingToken` | `adanos_market_sentiment_api/models/crypto_trending_token.py` |
| `GetRedditCryptoTrendingAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody` | `adanos_market_sentiment_api/errors/get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HistoricalLimitError` | `adanos_market_sentiment_api/models/historical_limit_error.py` |
| `Response422GetredditcryptotrendingGetRedditCryptoTrending` | `adanos_market_sentiment_api/models/unions/response422_getredditcryptotrending_get_reddit_crypto_trending.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_crypto.search_reddit_crypto

- **Route**: `GET /reddit/crypto/v1/search`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def search_reddit_crypto(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `q`
- **Params**: `q` — query · `limit` — query
- **Returns (parsed)**: `CryptoSearchResponse`
- **Returns (raw)**: `ApiResult[CryptoSearchResponse, SearchRedditCryptoErrorBody]`
- **Error**: `SearchRedditCryptoErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `Response422SearchredditcryptoSearchRedditCrypto` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CryptoSearchResponse` | `adanos_market_sentiment_api/models/crypto_search_response.py` |
| `SearchRedditCryptoErrorBody` | `adanos_market_sentiment_api/errors/search_reddit_crypto_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `Response422SearchredditcryptoSearchRedditCrypto` | `adanos_market_sentiment_api/models/unions/response422_searchredditcrypto_search_reddit_crypto.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.reddit_crypto.search_reddit_crypto1

- **Route**: `GET /search`
- **Auth**: `api_key_auth`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def search_reddit_crypto1(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `q`
- **Params**: `q` — query · `limit` — query
- **Returns (parsed)**: `CryptoSearchResponse`
- **Returns (raw)**: `ApiResult[CryptoSearchResponse, SearchRedditCrypto1ErrorBody]`
- **Error**: `SearchRedditCrypto1ErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 503, 504] · `Response422SearchredditcryptoSearchRedditCrypto` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CryptoSearchResponse` | `adanos_market_sentiment_api/models/crypto_search_response.py` |
| `SearchRedditCrypto1ErrorBody` | `adanos_market_sentiment_api/errors/search_reddit_crypto1_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `Response422SearchredditcryptoSearchRedditCrypto` | `adanos_market_sentiment_api/models/unions/response422_searchredditcrypto_search_reddit_crypto.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

