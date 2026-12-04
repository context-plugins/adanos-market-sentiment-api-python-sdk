<!-- Generated file — do not edit; regenerated with the SDK. -->

# FinanceSentiment — operations

Accessor: `client.finance_sentiment` · Source: `adanos_market_sentiment_api/apis/finance_sentiment.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.finance_sentiment.analyze_sentiment_text

- **Route**: `POST /analyze`
- **Auth**: `api_key_auth`
- **Server**: `default`
- **Signature**: `def analyze_sentiment_text(body: SentimentAnalyzeRequest | SentimentAnalyzeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SentimentAnalyzeResponse`
- **Returns (raw)**: `ApiResult[SentimentAnalyzeResponse, AnalyzeSentimentTextErrorBody]`
- **Error**: `AnalyzeSentimentTextErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401] · `Any` [403, 503] · `HttpValidationError` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SentimentAnalyzeRequest` | `adanos_market_sentiment_api/models/sentiment_analyze_request.py` |
| `SentimentAnalyzeRequestDict` | `adanos_market_sentiment_api/models/sentiment_analyze_request.py` |
| `SentimentAnalyzeResponse` | `adanos_market_sentiment_api/models/sentiment_analyze_response.py` |
| `AnalyzeSentimentTextErrorBody` | `adanos_market_sentiment_api/errors/analyze_sentiment_text_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HttpValidationError` | `adanos_market_sentiment_api/models/http_validation_error.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

### client.finance_sentiment.analyze_sentiment_text1

- **Route**: `POST /sentiment/v1/analyze`
- **Auth**: `api_key_auth`
- **Server**: `default`
- **Signature**: `def analyze_sentiment_text1(body: SentimentAnalyzeRequest | SentimentAnalyzeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SentimentAnalyzeResponse`
- **Returns (raw)**: `ApiResult[SentimentAnalyzeResponse, AnalyzeSentimentText1ErrorBody]`
- **Error**: `AnalyzeSentimentText1ErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401] · `Any` [403, 503] · `HttpValidationError` [422] · `RateLimitError` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SentimentAnalyzeRequest` | `adanos_market_sentiment_api/models/sentiment_analyze_request.py` |
| `SentimentAnalyzeRequestDict` | `adanos_market_sentiment_api/models/sentiment_analyze_request.py` |
| `SentimentAnalyzeResponse` | `adanos_market_sentiment_api/models/sentiment_analyze_response.py` |
| `AnalyzeSentimentText1ErrorBody` | `adanos_market_sentiment_api/errors/analyze_sentiment_text1_error.py` |
| `ErrorResponse` | `adanos_market_sentiment_api/models/error_response.py` |
| `HttpValidationError` | `adanos_market_sentiment_api/models/http_validation_error.py` |
| `RateLimitError` | `adanos_market_sentiment_api/models/rate_limit_error.py` |

