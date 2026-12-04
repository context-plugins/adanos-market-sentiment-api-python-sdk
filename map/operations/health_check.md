<!-- Generated file — do not edit; regenerated with the SDK. -->

# HealthCheck — operations

Accessor: `client.health_check` · Source: `adanos_market_sentiment_api/apis/health_check.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.health_check.get_health

- **Route**: `GET /reddit/stocks/v1/health`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_health(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `HealthResponse`
- **Returns (raw)**: `ApiResult[HealthResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `HealthResponse` | `adanos_market_sentiment_api/models/health_response.py` |

### client.health_check.get_news_health

- **Route**: `GET /news/stocks/v1/health`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_news_health(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `HealthResponse`
- **Returns (raw)**: `ApiResult[HealthResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `HealthResponse` | `adanos_market_sentiment_api/models/health_response.py` |

### client.health_check.get_polymarket_health

- **Route**: `GET /polymarket/stocks/v1/health`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_polymarket_health(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `PolymarketHealthResponse`
- **Returns (raw)**: `ApiResult[PolymarketHealthResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `PolymarketHealthResponse` | `adanos_market_sentiment_api/models/polymarket_health_response.py` |

### client.health_check.get_reddit_crypto_health

- **Route**: `GET /reddit/crypto/v1/health`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_reddit_crypto_health(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `CryptoHealthResponse`
- **Returns (raw)**: `ApiResult[CryptoHealthResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `CryptoHealthResponse` | `adanos_market_sentiment_api/models/crypto_health_response.py` |

### client.health_check.get_root_health

- **Route**: `GET /health`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_root_health(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `RootHealthResponse`
- **Returns (raw)**: `ApiResult[RootHealthResponse, GetRootHealthErrorBody]`
- **Error**: `GetRootHealthErrorBody` — **Case A (typed)**
- **Error arms**: `RootHealthResponse` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RootHealthResponse` | `adanos_market_sentiment_api/models/root_health_response.py` |
| `GetRootHealthErrorBody` | `adanos_market_sentiment_api/errors/get_root_health_error.py` |

### client.health_check.get_x_health

- **Route**: `GET /x/stocks/v1/health`
- **Server**: `default_adanos_market_sentiment_api_documentation_health_check_api`
- **Signature**: `def get_x_health(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `XHealthResponse`
- **Returns (raw)**: `ApiResult[XHealthResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XHealthResponse` | `adanos_market_sentiment_api/models/x_health_response.py` |

