# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AdanosMarketSentimentApiClient](adanos_market_sentiment_api/client.py)

## FinanceSentiment

> Source: [FinanceSentiment](adanos_market_sentiment_api/apis/finance_sentiment.py)

<details>
<summary><code>def analyze_sentiment_text(body: SentimentAnalyzeRequest | SentimentAnalyzeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SentimentAnalyzeResponse, AnalyzeSentimentTextErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Professional account required.** Free and Hobby accounts cannot use this endpoint.

Analyze a single financial or trading text using the Adanos finance-tuned sentiment engine.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.finance_sentiment.with_raw_response.analyze_sentiment_text(
    SentimentAnalyzeRequest(text="TSLA looks like a short squeeze setup, loading calls")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SentimentAnalyzeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AnalyzeSentimentTextErrorBody
```

**Async**

```python
result = await async_client.finance_sentiment.with_raw_response.analyze_sentiment_text(
    SentimentAnalyzeRequest(text="TSLA looks like a short squeeze setup, loading calls")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SentimentAnalyzeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AnalyzeSentimentTextErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SentimentAnalyzeRequest](adanos_market_sentiment_api/models/sentiment_analyze_request.py) \| [SentimentAnalyzeRequestDict](adanos_market_sentiment_api/models/sentiment_analyze_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[SentimentAnalyzeResponse](adanos_market_sentiment_api/models/sentiment_analyze_response.py), [AnalyzeSentimentTextErrorBody](adanos_market_sentiment_api/errors/analyze_sentiment_text_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SentimentAnalyzeResponse](adanos_market_sentiment_api/models/sentiment_analyze_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[AnalyzeSentimentTextErrorBody](adanos_market_sentiment_api/errors/analyze_sentiment_text_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403, 503 | <code>Any</code> |
| 422 | <code>[HttpValidationError](adanos_market_sentiment_api/models/http_validation_error.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def analyze_sentiment_text1(body: SentimentAnalyzeRequest | SentimentAnalyzeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SentimentAnalyzeResponse, AnalyzeSentimentText1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Professional account required.** Free and Hobby accounts cannot use this endpoint.

Returns the sentiment of one financial text, such as a news headline or a sentence about a company. Pass `target` (for example `Apple` or `AAPL`) to get the sentiment for that company. Scored by Adanos News Sentiment 5.5, our own model built for financial news.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.finance_sentiment.with_raw_response.analyze_sentiment_text1(
    SentimentAnalyzeRequest(text="Apple beats earnings estimates and raises its dividend")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SentimentAnalyzeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AnalyzeSentimentText1ErrorBody
```

**Async**

```python
result = await async_client.finance_sentiment.with_raw_response.analyze_sentiment_text1(
    SentimentAnalyzeRequest(text="Apple beats earnings estimates and raises its dividend")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SentimentAnalyzeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AnalyzeSentimentText1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SentimentAnalyzeRequest](adanos_market_sentiment_api/models/sentiment_analyze_request.py) \| [SentimentAnalyzeRequestDict](adanos_market_sentiment_api/models/sentiment_analyze_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[SentimentAnalyzeResponse](adanos_market_sentiment_api/models/sentiment_analyze_response.py), [AnalyzeSentimentText1ErrorBody](adanos_market_sentiment_api/errors/analyze_sentiment_text1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SentimentAnalyzeResponse](adanos_market_sentiment_api/models/sentiment_analyze_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[AnalyzeSentimentText1ErrorBody](adanos_market_sentiment_api/errors/analyze_sentiment_text1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403, 503 | <code>Any</code> |
| 422 | <code>[HttpValidationError](adanos_market_sentiment_api/models/http_validation_error.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HealthCheck

> Source: [HealthCheck](adanos_market_sentiment_api/apis/health_check.py)

<details>
<summary><code>def get_health(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[HealthResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Shows whether Reddit Stocks data collection is running and when it last ran. No API key needed.

`scheduler.last_scrape` is the time of the most recent collection. For data, use `/trending`, `/stock/{ticker}` or `/search`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.health_check.with_raw_response.get_health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type HealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.health_check.with_raw_response.get_health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type HealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[HealthResponse](adanos_market_sentiment_api/models/health_response.py), [RawError](adanos_market_sentiment_api/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[HealthResponse](adanos_market_sentiment_api/models/health_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](adanos_market_sentiment_api/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_news_health(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[HealthResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Shows whether News data collection is running and when it last ran. No API key needed.

`scheduler.last_scrape` is the time of the most recent collection. For data, use `/trending`, `/stock/{ticker}` or `/search`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.health_check.with_raw_response.get_news_health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type HealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.health_check.with_raw_response.get_news_health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type HealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[HealthResponse](adanos_market_sentiment_api/models/health_response.py), [RawError](adanos_market_sentiment_api/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[HealthResponse](adanos_market_sentiment_api/models/health_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](adanos_market_sentiment_api/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_polymarket_health(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PolymarketHealthResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Shows whether Polymarket data collection is running and when it last ran. No API key needed.

`scheduler.last_scrape` is the time of the most recent collection. For data, use `/trending`, `/stock/{ticker}` or `/search`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.health_check.with_raw_response.get_polymarket_health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolymarketHealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.health_check.with_raw_response.get_polymarket_health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolymarketHealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[PolymarketHealthResponse](adanos_market_sentiment_api/models/polymarket_health_response.py), [RawError](adanos_market_sentiment_api/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[PolymarketHealthResponse](adanos_market_sentiment_api/models/polymarket_health_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](adanos_market_sentiment_api/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reddit_crypto_health(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CryptoHealthResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Shows whether Reddit Crypto data collection is running and when it last ran. No API key needed.

`scheduler.last_scrape` is the time of the most recent collection. For data, use `/trending`, `/token/{symbol}` or `/search`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.health_check.with_raw_response.get_reddit_crypto_health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoHealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.health_check.with_raw_response.get_reddit_crypto_health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoHealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[CryptoHealthResponse](adanos_market_sentiment_api/models/crypto_health_response.py), [RawError](adanos_market_sentiment_api/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[CryptoHealthResponse](adanos_market_sentiment_api/models/crypto_health_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](adanos_market_sentiment_api/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_root_health(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RootHealthResponse, GetRootHealthErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Checks the database and data collection for every platform in one call.

No API key needed. This check is slower than the per-platform `/health`
endpoints, so poll those for routine monitoring.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.health_check.with_raw_response.get_root_health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RootHealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRootHealthErrorBody
```

**Async**

```python
result = await async_client.health_check.with_raw_response.get_root_health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RootHealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRootHealthErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[RootHealthResponse](adanos_market_sentiment_api/models/root_health_response.py), [GetRootHealthErrorBody](adanos_market_sentiment_api/errors/get_root_health_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RootHealthResponse](adanos_market_sentiment_api/models/root_health_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetRootHealthErrorBody](adanos_market_sentiment_api/errors/get_root_health_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 503 | <code>[RootHealthResponse](adanos_market_sentiment_api/models/root_health_response.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_x_health(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[XHealthResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Shows whether X/Twitter data collection is running and when it last ran. No API key needed.

`scheduler.last_scrape` is the time of the most recent collection. For data, use `/trending`, `/stock/{ticker}` or `/search`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.health_check.with_raw_response.get_x_health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type XHealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.health_check.with_raw_response.get_x_health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type XHealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[XHealthResponse](adanos_market_sentiment_api/models/x_health_response.py), [RawError](adanos_market_sentiment_api/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[XHealthResponse](adanos_market_sentiment_api/models/x_health_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[RawError](adanos_market_sentiment_api/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## NewsStocks

> Source: [NewsStocks](adanos_market_sentiment_api/apis/news_stocks.py)

<details>
<summary><code>def compare_news_stocks(tickers: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[NewsCompareResponse, CompareNewsStocksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Compare up to 10 companies side by side using news coverage.

Use it for watchlists: one compact row per ticker.
Results are sorted by `buzz_score` descending and include `trend`, `trend_history`, `source_count`, `sentiment_score`, `bullish_pct` and `bearish_pct`.
`trend` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and source breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today).
Each requested ticker gets one row. Tickers without activity in the period, including unsupported ones, return zeroed metrics. Unsupported tickers have no company name; use `/search` to check support.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news_stocks.with_raw_response.compare_news_stocks("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsCompareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompareNewsStocksErrorBody
```

**Async**

```python
result = await async_client.news_stocks.with_raw_response.compare_news_stocks("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsCompareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompareNewsStocksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tickers</code> | <code>str</code> | Comma-separated News tickers. News company key: 1-32 ASCII letters/digits with an optional documented venue suffix, case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B, BRK-B), hyphens, ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only if assigned to that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one time series; ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR, .CA, .CL, .CN, .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L, .LS, .MC, .MI, .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS, .ST, .SW, .SZ, .T, .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA. Unknown keys, ambiguous keys and known companies without activity return zero-activity entries; Compare does not distinguish these states. |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[NewsCompareResponse](adanos_market_sentiment_api/models/news_compare_response.py), [CompareNewsStocksErrorBody](adanos_market_sentiment_api/errors/compare_news_stocks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[NewsCompareResponse](adanos_market_sentiment_api/models/news_compare_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[CompareNewsStocksErrorBody](adanos_market_sentiment_api/errors/compare_news_stocks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CompareLimitError](adanos_market_sentiment_api/models/compare_limit_error.py)</code> |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422ComparenewsstocksCompareNewsStocks](adanos_market_sentiment_api/models/unions/response422_comparenewsstocks_compare_news_stocks.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(tickers: str, *, from_: Date | None = None, to: Date | None = None, days: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[NewsCompareResponse, CompareNewsStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Compare multiple stock tickers side by side using the news sentiment dataset and buzz model.

Use it when you already know the tickers and want a compact ranked table instead of full detail reports.
Results are sorted by `buzz_score` descending and include `trend`, `trend_history`, `source_count`, `sentiment_score`, `bullish_pct` and `bearish_pct`.
`trend` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and source breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news_stocks.with_raw_response.compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsCompareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompareNewsStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
```

**Async**

```python
result = await async_client.news_stocks.with_raw_response.compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsCompareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompareNewsStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tickers</code> | <code>str</code> | Comma-separated list of ticker symbols (e.g., TSLA,NVDA,AMD) |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>days</code> | <code>int \| None</code> | Deprecated v1 compatibility shorthand. Prefer `from` and `to` for reproducible UTC date windows.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[NewsCompareResponse](adanos_market_sentiment_api/models/news_compare_response.py), [CompareNewsStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[NewsCompareResponse](adanos_market_sentiment_api/models/news_compare_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[CompareNewsStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CompareLimitError](adanos_market_sentiment_api/models/compare_limit_error.py)</code> |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422ComparenewsstocksCompareNewsStocks](adanos_market_sentiment_api/models/unions/response422_comparenewsstocks_compare_news_stocks.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_news_market_sentiment(*, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[NewsMarketSentimentResponse, GetNewsMarketSentimentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one reading for all stock news coverage: overall buzz, sentiment split, activity trend, breadth and the `drivers` behind it, ranked by `buzz_score`.

Here `buzz_score` compares overall stock news flow with its own trailing 90-day baseline:
- around `50` = normal news activity
- higher = broader coverage than usual
- lower = quieter than usual

`trend` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and source breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today).

Use `sentiment_score`, `bullish_pct` and `bearish_pct` for direction.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news_stocks.with_raw_response.get_news_market_sentiment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsMarketSentimentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsMarketSentimentErrorBody
```

**Async**

```python
result = await async_client.news_stocks.with_raw_response.get_news_market_sentiment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsMarketSentimentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsMarketSentimentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[NewsMarketSentimentResponse](adanos_market_sentiment_api/models/news_market_sentiment_response.py), [GetNewsMarketSentimentErrorBody](adanos_market_sentiment_api/errors/get_news_market_sentiment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[NewsMarketSentimentResponse](adanos_market_sentiment_api/models/news_market_sentiment_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetNewsMarketSentimentErrorBody](adanos_market_sentiment_api/errors/get_news_market_sentiment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetnewsmarketsentimentGetNewsMarketSentiment](adanos_market_sentiment_api/models/unions/response422_getnewsmarketsentiment_get_news_market_sentiment.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(*, from_: Date | None = None, to: Date | None = None, days: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[NewsMarketSentimentResponse, GetNewsMarketSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the service-level News market sentiment snapshot across all tracked stocks when you want a single News-wide market state instead of per-ticker rankings.
It includes service-wide buzz, sentiment split, activity trend, breadth metrics and the top drivers by current `buzz_score`.

`buzz_score` here means relative News market heat, not pure bullishness.
It measures how hot overall stock news flow is versus News' own trailing 90-day baseline:
- around `50` = normal news activity
- higher = broader coverage than usual
- lower = quieter than usual

`trend` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and source breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today).

Use `sentiment_score`, `bullish_pct` and `bearish_pct` for direction.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news_stocks.with_raw_response.get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsMarketSentimentResponse
    case Failure(error=error):
        # TODO: Handle 'error' of type GetNewsMarketSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
        ...
```

**Async**

```python
result = await async_client.news_stocks.with_raw_response.get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsMarketSentimentResponse
    case Failure(error=error):
        # TODO: Handle 'error' of type GetNewsMarketSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
        ...
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>days</code> | <code>int \| None</code> | Deprecated v1 compatibility shorthand. Prefer `from` and `to` for reproducible UTC date windows.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[NewsMarketSentimentResponse](adanos_market_sentiment_api/models/news_market_sentiment_response.py), [GetNewsMarketSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[NewsMarketSentimentResponse](adanos_market_sentiment_api/models/news_market_sentiment_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetNewsMarketSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetnewsmarketsentimentGetNewsMarketSentiment](adanos_market_sentiment_api/models/unions/response422_getnewsmarketsentiment_get_news_market_sentiment.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_news_stats(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[NewsStatsResponse, GetNewsStatsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns high-level coverage statistics for the news stocks dataset.

Includes:
- total mention rows stored
- distinct tickers with news data
- today's UTC mention and distinct ticker counts
- total supported tickers in the reference universe

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news_stocks.with_raw_response.get_news_stats()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsStatsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsStatsErrorBody
```

**Async**

```python
result = await async_client.news_stocks.with_raw_response.get_news_stats()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsStatsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsStatsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[NewsStatsResponse](adanos_market_sentiment_api/models/news_stats_response.py), [GetNewsStatsErrorBody](adanos_market_sentiment_api/errors/get_news_stats_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[NewsStatsResponse](adanos_market_sentiment_api/models/news_stats_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetNewsStatsErrorBody](adanos_market_sentiment_api/errors/get_news_stats_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 422 | <code>[HttpValidationError](adanos_market_sentiment_api/models/http_validation_error.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_news_stock_explanation(ticker: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StockExplanationResponse, GetNewsStockExplanationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an AI-generated explanation for why a stock is trending in the news dataset, anchored to article evidence.

**Includes:**
- `explanation`: 1-2 sentence summary of why the stock is trending
- `cached`: whether this was served from cache
- `generated_at`: when the explanation was generated
- `model`: the language model that wrote the explanation

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news_stocks.with_raw_response.get_news_stock_explanation("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StockExplanationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsStockExplanationErrorBody
```

**Async**

```python
result = await async_client.news_stocks.with_raw_response.get_news_stock_explanation("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StockExplanationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsStockExplanationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ticker</code> | <code>str</code> | News company key: 1-32 ASCII letters/digits with an optional documented venue suffix, case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B, BRK-B), hyphens, ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only if assigned to that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one time series; ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR, .CA, .CL, .CN, .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L, .LS, .MC, .MI, .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS, .ST, .SW, .SZ, .T, .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[StockExplanationResponse](adanos_market_sentiment_api/models/stock_explanation_response.py), [GetNewsStockExplanationErrorBody](adanos_market_sentiment_api/errors/get_news_stock_explanation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StockExplanationResponse](adanos_market_sentiment_api/models/stock_explanation_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetNewsStockExplanationErrorBody](adanos_market_sentiment_api/errors/get_news_stock_explanation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetnewsstockexplanationGetNewsStockExplanation](adanos_market_sentiment_api/models/unions/response422_getnewsstockexplanation_get_news_stock_explanation.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| 503 | <code>Any</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_news_stock_explanation1(ticker: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StockExplanationResponse, GetNewsStockExplanation1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an AI-generated explanation for why a stock is trending in the news dataset, anchored to article evidence.

**Includes:**
- `explanation`: 1-2 sentence summary of why the stock is trending
- `cached`: whether this was served from cache
- `generated_at`: when the explanation was generated
- `model`: which LLM model generated the explanation

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news_stocks.with_raw_response.get_news_stock_explanation1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StockExplanationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsStockExplanation1ErrorBody
```

**Async**

```python
result = await async_client.news_stocks.with_raw_response.get_news_stock_explanation1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StockExplanationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsStockExplanation1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ticker</code> | <code>str</code> | Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[StockExplanationResponse](adanos_market_sentiment_api/models/stock_explanation_response.py), [GetNewsStockExplanation1ErrorBody](adanos_market_sentiment_api/errors/get_news_stock_explanation1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StockExplanationResponse](adanos_market_sentiment_api/models/stock_explanation_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetNewsStockExplanation1ErrorBody](adanos_market_sentiment_api/errors/get_news_stock_explanation1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetnewsstockexplanationGetNewsStockExplanation](adanos_market_sentiment_api/models/unions/response422_getnewsstockexplanation_get_news_stock_explanation.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| 503 | <code>Any</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_news_stock_mentions(ticker: str, *, from_: Date | None = None, to: Date | None = None, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[NewsRawMentionsResponse, GetNewsStockMentionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns raw news mention rows for a specific stock ticker within the live raw-data retention window.
**Professional account required.** Free and Hobby accounts cannot use this endpoint.

**Use this endpoint when you need:**
- article-level snippets
- original timestamps
- source attribution for raw rows

**Notes:**
- Use `from` and `to` for explicit UTC date windows
- Results are ordered newest first and support deterministic `offset` + `limit` pagination
- supported tickers with no rows return `200` with `results=[]`
- unsupported tickers return `404`, regardless of the requested window or offset

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news_stocks.with_raw_response.get_news_stock_mentions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsRawMentionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsStockMentionsErrorBody
```

**Async**

```python
result = await async_client.news_stocks.with_raw_response.get_news_stock_mentions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsRawMentionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsStockMentionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ticker</code> | <code>str</code> | News company key: 1-32 ASCII letters/digits with an optional documented venue suffix, case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B, BRK-B), hyphens, ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only if assigned to that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one time series; ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR, .CA, .CL, .CN, .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L, .LS, .MC, .MI, .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS, .ST, .SW, .SZ, .T, .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA. |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of raw mentions to return<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | Number of raw mention rows to skip for offset-based pagination.<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[NewsRawMentionsResponse](adanos_market_sentiment_api/models/news_raw_mentions_response.py), [GetNewsStockMentionsErrorBody](adanos_market_sentiment_api/errors/get_news_stock_mentions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[NewsRawMentionsResponse](adanos_market_sentiment_api/models/news_raw_mentions_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetNewsStockMentionsErrorBody](adanos_market_sentiment_api/errors/get_news_stock_mentions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>[UnsupportedAssetError](adanos_market_sentiment_api/models/unsupported_asset_error.py)</code> |
| 422 | <code>[Response422GetnewsstockmentionsGetNewsStockMentions](adanos_market_sentiment_api/models/unions/response422_getnewsstockmentions_get_news_stock_mentions.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api(ticker: str, *, from_: Date | None = None, to: Date | None = None, days: int | None = None, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[NewsRawMentionsResponse, GetNewsStockMentionsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns raw news mention rows for a specific stock ticker within the live raw-data retention window.
**Professional account required.** Free and Hobby accounts cannot use this endpoint.

**Use this endpoint when you need:**
- article-level snippets
- original timestamps
- source attribution for raw rows

**Notes:**
- Use `from` and `to` for explicit UTC date windows
- Results are ordered newest first and support deterministic `offset` + `limit` pagination
- empty result sets return `200` with `results=[]`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news_stocks.with_raw_response.get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsRawMentionsResponse
    case Failure(error=error):
        # TODO: Handle 'error' of type GetNewsStockMentionsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
        ...
```

**Async**

```python
result = await async_client.news_stocks.with_raw_response.get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsRawMentionsResponse
    case Failure(error=error):
        # TODO: Handle 'error' of type GetNewsStockMentionsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
        ...
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ticker</code> | <code>str</code> | Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME) |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>days</code> | <code>int \| None</code> | Deprecated v1 compatibility shorthand. Prefer `from` and `to` for reproducible UTC date windows.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of raw mentions to return<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | Number of raw mention rows to skip for offset-based pagination.<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[NewsRawMentionsResponse](adanos_market_sentiment_api/models/news_raw_mentions_response.py), [GetNewsStockMentionsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[NewsRawMentionsResponse](adanos_market_sentiment_api/models/news_raw_mentions_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetNewsStockMentionsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetnewsstockmentionsGetNewsStockMentions](adanos_market_sentiment_api/models/unions/response422_getnewsstockmentions_get_news_stock_mentions.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_news_stock_sentiment(ticker: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[NewsStockSentiment, GetNewsStockSentimentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the news report for one stock ticker.

**Includes:**
- `buzz_score`: normalized news activity score for the selected period
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and source breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals
- `mentions`, `source_count`: coverage volume and source breadth signals
- `daily_trend`: daily news activity and sentiment values
- `top_mentions`: representative recent articles from the selected period, with source attribution
- `top_sources`: top source contributors by mention count

Returns `200` with `found: false` when the ticker is supported but this service
has no qualifying data in the requested window. Returns `404` only when the
ticker is unsupported.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news_stocks.with_raw_response.get_news_stock_sentiment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsStockSentiment
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsStockSentimentErrorBody
```

**Async**

```python
result = await async_client.news_stocks.with_raw_response.get_news_stock_sentiment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsStockSentiment
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsStockSentimentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ticker</code> | <code>str</code> | News company key: 1-32 ASCII letters/digits with an optional documented venue suffix, case-insensitive. Examples: BRK, EADSY, ABX.DE. Share classes (BRK.A, BRK.B, BRK-B), hyphens, ampersands, cashtags and unknown suffixes return 422. A documented suffix resolves only if assigned to that issuer; other well-formed keys return 404 on individual endpoints. One issuer is one time series; ETFs stay separate issuers. Venue suffixes: .AE, .AS, .AT, .AX, .BA, .BD, .BK, .BO, .BR, .CA, .CL, .CN, .CO, .DE, .DU, .F, .HA, .HE, .HK, .HM, .IC, .IR, .IS, .JK, .JO, .KL, .KQ, .KS, .KW, .L, .LS, .MC, .MI, .MU, .MX, .NE, .NS, .NZ, .OL, .PA, .PR, .PS, .QA, .RO, .SA, .SAU, .SG, .SI, .SN, .SS, .ST, .SW, .SZ, .T, .TA, .TO, .TW, .TWO, .V, .VI, .VN, .WA. |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[NewsStockSentiment](adanos_market_sentiment_api/models/news_stock_sentiment.py), [GetNewsStockSentimentErrorBody](adanos_market_sentiment_api/errors/get_news_stock_sentiment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[NewsStockSentiment](adanos_market_sentiment_api/models/news_stock_sentiment.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetNewsStockSentimentErrorBody](adanos_market_sentiment_api/errors/get_news_stock_sentiment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>[UnsupportedAssetError](adanos_market_sentiment_api/models/unsupported_asset_error.py)</code> |
| 422 | <code>[Response422GetnewsstocksentimentGetNewsStockSentiment](adanos_market_sentiment_api/models/unions/response422_getnewsstocksentiment_get_news_stock_sentiment.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(ticker: str, *, from_: Date | None = None, to: Date | None = None, days: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[NewsStockSentiment, GetNewsStockSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Return the detailed news sentiment report for one stock ticker.

**Includes:**
- `buzz_score`: normalized news activity score for the selected period
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and source breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals
- `mentions`, `source_count`: coverage volume and source breadth signals
- `daily_trend`: daily news activity and sentiment values
- `top_mentions`: representative recent articles from the selected period, with source attribution
- `top_sources`: top source contributors by mention count

Returns `200` with `found: false` when the ticker is supported but this service
has no qualifying data in the requested window. Returns `404` only when the
ticker is unsupported.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news_stocks.with_raw_response.get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsStockSentiment
    case Failure(error=error):
        # TODO: Handle 'error' of type GetNewsStockSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
        ...
```

**Async**

```python
result = await async_client.news_stocks.with_raw_response.get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsStockSentiment
    case Failure(error=error):
        # TODO: Handle 'error' of type GetNewsStockSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
        ...
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ticker</code> | <code>str</code> | Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME) |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>days</code> | <code>int \| None</code> | Deprecated v1 compatibility shorthand. Prefer `from` and `to` for reproducible UTC date windows.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[NewsStockSentiment](adanos_market_sentiment_api/models/news_stock_sentiment.py), [GetNewsStockSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[NewsStockSentiment](adanos_market_sentiment_api/models/news_stock_sentiment.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetNewsStockSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>[UnsupportedAssetError](adanos_market_sentiment_api/models/unsupported_asset_error.py)</code> |
| 422 | <code>[Response422GetnewsstocksentimentGetNewsStockSentiment](adanos_market_sentiment_api/models/unions/response422_getnewsstocksentiment_get_news_stock_sentiment.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_news_trending_countries(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, source: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[NewsTrendingCountry], GetNewsTrendingCountriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the countries with the strongest aggregated news coverage activity in the selected period, ranked by `buzz_score`.

**Includes:**
- `buzz_score`: normalized 0-100 activity score used for ranking
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and source breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `mentions`, `unique_tickers`, `source_count`: coverage volume and breadth signals
- `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals
- `top_tickers`: up to 5 tickers driving the country result

Use `source` only when you want the ranking filtered to one publisher or source family.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news_stocks.with_raw_response.get_news_trending_countries()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[NewsTrendingCountry]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsTrendingCountriesErrorBody
```

**Async**

```python
result = await async_client.news_stocks.with_raw_response.get_news_trending_countries()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[NewsTrendingCountry]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsTrendingCountriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Number of items to skip for pagination<br>**Default**: <code>0</code> |
| <code>source</code> | <code>str \| None</code> | Optional source filter (strict canonical source id or known alias)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;list&#91;[NewsTrendingCountry](adanos_market_sentiment_api/models/news_trending_country.py)&#93;, [GetNewsTrendingCountriesErrorBody](adanos_market_sentiment_api/errors/get_news_trending_countries_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[NewsTrendingCountry](adanos_market_sentiment_api/models/news_trending_country.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetNewsTrendingCountriesErrorBody](adanos_market_sentiment_api/errors/get_news_trending_countries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>Any</code> |
| 422 | <code>[Response422GetnewstrendingcountriesGetNewsTrendingCountries](adanos_market_sentiment_api/models/unions/response422_getnewstrendingcountries_get_news_trending_countries.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api(*, from_: Date | None = None, to: Date | None = None, days: int | None = None, limit: int | None = 20, offset: int | None = 0, source: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[NewsTrendingCountry], GetNewsTrendingCountriesAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the countries with the strongest aggregated news coverage activity in the selected period, ranked by `buzz_score`.

**Includes:**
- `buzz_score`: normalized 0-100 activity score used for ranking
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and source breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `mentions`, `unique_tickers`, `source_count`: coverage volume and breadth signals
- `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals
- `top_tickers`: up to 5 tickers driving the country result

Use `source` only when you want the ranking filtered to one publisher or source family.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news_stocks.with_raw_response.get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[NewsTrendingCountry]
    case Failure(error=error):
        # TODO: Handle 'error' of type
        # GetNewsTrendingCountriesAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
        ...
```

**Async**

```python
result = await async_client.news_stocks.with_raw_response.get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[NewsTrendingCountry]
    case Failure(error=error):
        # TODO: Handle 'error' of type
        # GetNewsTrendingCountriesAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
        ...
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>days</code> | <code>int \| None</code> | Deprecated v1 compatibility shorthand. Prefer `from` and `to` for reproducible UTC date windows.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Number of items to skip for pagination<br>**Default**: <code>0</code> |
| <code>source</code> | <code>str \| None</code> | Optional source filter (strict canonical source id or known alias)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;list&#91;[NewsTrendingCountry](adanos_market_sentiment_api/models/news_trending_country.py)&#93;, [GetNewsTrendingCountriesAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[NewsTrendingCountry](adanos_market_sentiment_api/models/news_trending_country.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetNewsTrendingCountriesAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>Any</code> |
| 422 | <code>[Response422GetnewstrendingcountriesGetNewsTrendingCountries](adanos_market_sentiment_api/models/unions/response422_getnewstrendingcountries_get_news_trending_countries.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_news_trending_sectors(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, source: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[NewsTrendingSector], GetNewsTrendingSectorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the sectors with the strongest aggregated news coverage activity in the selected period, ranked by `buzz_score`.

**Includes:**
- `buzz_score`: normalized 0-100 activity score used for ranking
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and source breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `mentions`, `unique_tickers`, `source_count`: coverage volume and breadth signals
- `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals
- `top_tickers`: up to 5 tickers driving the sector result

Use `source` only when you want the ranking filtered to one publisher or source family.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news_stocks.with_raw_response.get_news_trending_sectors()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[NewsTrendingSector]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsTrendingSectorsErrorBody
```

**Async**

```python
result = await async_client.news_stocks.with_raw_response.get_news_trending_sectors()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[NewsTrendingSector]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsTrendingSectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Number of items to skip for pagination<br>**Default**: <code>0</code> |
| <code>source</code> | <code>str \| None</code> | Optional source filter (strict canonical source id or known alias)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;list&#91;[NewsTrendingSector](adanos_market_sentiment_api/models/news_trending_sector.py)&#93;, [GetNewsTrendingSectorsErrorBody](adanos_market_sentiment_api/errors/get_news_trending_sectors_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[NewsTrendingSector](adanos_market_sentiment_api/models/news_trending_sector.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetNewsTrendingSectorsErrorBody](adanos_market_sentiment_api/errors/get_news_trending_sectors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>Any</code> |
| 422 | <code>[Response422GetnewstrendingsectorsGetNewsTrendingSectors](adanos_market_sentiment_api/models/unions/response422_getnewstrendingsectors_get_news_trending_sectors.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api(*, from_: Date | None = None, to: Date | None = None, days: int | None = None, limit: int | None = 20, offset: int | None = 0, source: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[NewsTrendingSector], GetNewsTrendingSectorsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the sectors with the strongest aggregated news coverage activity in the selected period, ranked by `buzz_score`.

**Includes:**
- `buzz_score`: normalized 0-100 activity score used for ranking
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and source breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `mentions`, `unique_tickers`, `source_count`: coverage volume and breadth signals
- `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals
- `top_tickers`: up to 5 tickers driving the sector result

Use `source` only when you want the ranking filtered to one publisher or source family.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news_stocks.with_raw_response.get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[NewsTrendingSector]
    case Failure(error=error):
        # TODO: Handle 'error' of type GetNewsTrendingSectorsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
        ...
```

**Async**

```python
result = await async_client.news_stocks.with_raw_response.get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[NewsTrendingSector]
    case Failure(error=error):
        # TODO: Handle 'error' of type GetNewsTrendingSectorsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
        ...
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>days</code> | <code>int \| None</code> | Deprecated v1 compatibility shorthand. Prefer `from` and `to` for reproducible UTC date windows.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Number of items to skip for pagination<br>**Default**: <code>0</code> |
| <code>source</code> | <code>str \| None</code> | Optional source filter (strict canonical source id or known alias)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;list&#91;[NewsTrendingSector](adanos_market_sentiment_api/models/news_trending_sector.py)&#93;, [GetNewsTrendingSectorsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[NewsTrendingSector](adanos_market_sentiment_api/models/news_trending_sector.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetNewsTrendingSectorsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>Any</code> |
| 422 | <code>[Response422GetnewstrendingsectorsGetNewsTrendingSectors](adanos_market_sentiment_api/models/unions/response422_getnewstrendingsectors_get_news_trending_sectors.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_news_trending_stocks(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, type_: TypeOrStr | None = None, source: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[NewsTrendingStock], GetNewsTrendingStocksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the stocks with the strongest news coverage activity in the selected period, ranked by `buzz_score`.

**Includes:**
- `buzz_score`: normalized 0-100 activity score used for ranking
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and source breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals
- `mentions`, `source_count`: coverage volume and source breadth signals
- `trend_history`: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value describes today so far and can differ from the selected-period `buzz_score`; missing days are `0.0`

Use `source` only when you want the ranking filtered to one publisher or source family.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news_stocks.with_raw_response.get_news_trending_stocks()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[NewsTrendingStock]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsTrendingStocksErrorBody
```

**Async**

```python
result = await async_client.news_stocks.with_raw_response.get_news_trending_stocks()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[NewsTrendingStock]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsTrendingStocksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Number of items to skip for pagination<br>**Default**: <code>0</code> |
| <code>type_</code> | <code>[TypeOrStr](adanos_market_sentiment_api/models/enums/type.py) \| None</code> | Filter by asset type. Omit or use 'all' for all assets.<br>**Default**: <code>None</code> |
| <code>source</code> | <code>str \| None</code> | Optional source filter (strict canonical source id or known alias)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;list&#91;[NewsTrendingStock](adanos_market_sentiment_api/models/news_trending_stock.py)&#93;, [GetNewsTrendingStocksErrorBody](adanos_market_sentiment_api/errors/get_news_trending_stocks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[NewsTrendingStock](adanos_market_sentiment_api/models/news_trending_stock.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetNewsTrendingStocksErrorBody](adanos_market_sentiment_api/errors/get_news_trending_stocks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>Any</code> |
| 422 | <code>[Response422GetnewstrendingstocksGetNewsTrendingStocks](adanos_market_sentiment_api/models/unions/response422_getnewstrendingstocks_get_news_trending_stocks.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(*, from_: Date | None = None, to: Date | None = None, days: int | None = None, limit: int | None = 20, offset: int | None = 0, type_: TypeGetNewsTrendingStocksOrStr | None = None, source: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[NewsTrendingStock], GetNewsTrendingStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the stocks with the strongest news coverage activity in the selected period, ranked by `buzz_score`.

**Includes:**
- `buzz_score`: normalized 0-100 activity score used for ranking
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions/articles and source breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals
- `mentions`, `source_count`: coverage volume and source breadth signals
- `trend_history`: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value describes today so far and can differ from the selected-period `buzz_score`; missing days are `0.0`

Use `source` only when you want the ranking filtered to one publisher or source family.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news_stocks.with_raw_response.get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[NewsTrendingStock]
    case Failure(error=error):
        # TODO: Handle 'error' of type GetNewsTrendingStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
        ...
```

**Async**

```python
result = await async_client.news_stocks.with_raw_response.get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[NewsTrendingStock]
    case Failure(error=error):
        # TODO: Handle 'error' of type GetNewsTrendingStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
        ...
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>days</code> | <code>int \| None</code> | Deprecated v1 compatibility shorthand. Prefer `from` and `to` for reproducible UTC date windows.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Number of items to skip for pagination<br>**Default**: <code>0</code> |
| <code>type_</code> | <code>[TypeGetNewsTrendingStocksOrStr](adanos_market_sentiment_api/models/enums/type_get_news_trending_stocks.py) \| None</code> | Filter by asset type. Omit or use 'all' for all assets.<br>**Default**: <code>None</code> |
| <code>source</code> | <code>str \| None</code> | Optional source filter (strict canonical source id or known alias)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;list&#91;[NewsTrendingStock](adanos_market_sentiment_api/models/news_trending_stock.py)&#93;, [GetNewsTrendingStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[NewsTrendingStock](adanos_market_sentiment_api/models/news_trending_stock.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetNewsTrendingStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>Any</code> |
| 422 | <code>[Response422GetnewstrendingstocksGetNewsTrendingStocks](adanos_market_sentiment_api/models/unions/response422_getnewstrendingstocks_get_news_trending_stocks.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_news_stocks(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> ApiResult[NewsSearchResponse, SearchNewsStocksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search stocks by ticker, company name or alias in the News universe. Results prioritize exact ticker matches first, then prefixes, then name/alias matches and include a compact `summary` block for the last 7 UTC calendar days.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news_stocks.with_raw_response.search_news_stocks("some example string", limit=20)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchNewsStocksErrorBody
```

**Async**

```python
result = await async_client.news_stocks.with_raw_response.search_news_stocks("some example string", limit=20)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchNewsStocksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>q</code> | <code>str</code> | Search query (minimum 2 non-$ characters after trimming) |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results to return<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[NewsSearchResponse](adanos_market_sentiment_api/models/news_search_response.py), [SearchNewsStocksErrorBody](adanos_market_sentiment_api/errors/search_news_stocks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[NewsSearchResponse](adanos_market_sentiment_api/models/news_search_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[SearchNewsStocksErrorBody](adanos_market_sentiment_api/errors/search_news_stocks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 422 | <code>[Response422SearchnewsstocksSearchNewsStocks](adanos_market_sentiment_api/models/unions/response422_searchnewsstocks_search_news_stocks.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_news_stocks1(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> ApiResult[NewsSearchResponse, SearchNewsStocks1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search stocks by ticker, company name or alias in the News universe. Results prioritize exact ticker matches first, then prefixes, then name/alias matches and include a compact `summary` block for the last 7 UTC calendar days.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news_stocks.with_raw_response.search_news_stocks1("some example string", limit=20)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchNewsStocks1ErrorBody
```

**Async**

```python
result = await async_client.news_stocks.with_raw_response.search_news_stocks1("some example string", limit=20)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchNewsStocks1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>q</code> | <code>str</code> | Search query (minimum 2 non-$ characters after trimming) |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results to return<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[NewsSearchResponse](adanos_market_sentiment_api/models/news_search_response.py), [SearchNewsStocks1ErrorBody](adanos_market_sentiment_api/errors/search_news_stocks1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[NewsSearchResponse](adanos_market_sentiment_api/models/news_search_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[SearchNewsStocks1ErrorBody](adanos_market_sentiment_api/errors/search_news_stocks1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 422 | <code>[Response422SearchnewsstocksSearchNewsStocks](adanos_market_sentiment_api/models/unions/response422_searchnewsstocks_search_news_stocks.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PolymarketStocks

> Source: [PolymarketStocks](adanos_market_sentiment_api/apis/polymarket_stocks.py)

<details>
<summary><code>def compare_polymarket_stocks(tickers: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PolymarketCompareResponse, ComparePolymarketStocksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Compare up to 10 stock or ETF tickers side by side using Polymarket market activity.

Use it for watchlists: one compact row per ticker.
Results are sorted by `buzz_score` descending and include `trend`, `trend_history`, `trade_count`, `market_count`, `current_market_count`, `unique_traders`, `sentiment_score`, `bullish_pct`, `bearish_pct` and `total_liquidity`.
`trend` is flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market breadth and liquidity; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today).
Each requested ticker gets one row. Tickers are Instrument Graph keys, as on `/stock/{ticker}`; keys used before the Graph switch are not rewritten. Keys without activity in the period, including keys that are not Graph keys, return zeroed metrics. Keys that are not Graph keys have no company name; use `/search` to find a key.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.polymarket_stocks.with_raw_response.compare_polymarket_stocks("TSLA,NVDA,SKHY")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolymarketCompareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ComparePolymarketStocksErrorBody
```

**Async**

```python
result = await async_client.polymarket_stocks.with_raw_response.compare_polymarket_stocks("TSLA,NVDA,SKHY")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolymarketCompareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ComparePolymarketStocksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tickers</code> | <code>str</code> | Comma-separated Instrument Graph keys (max 10), same grammar as `/stock/{ticker}`. Keys that are not Graph keys return zero-activity rows without a company name. |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[PolymarketCompareResponse](adanos_market_sentiment_api/models/polymarket_compare_response.py), [ComparePolymarketStocksErrorBody](adanos_market_sentiment_api/errors/compare_polymarket_stocks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PolymarketCompareResponse](adanos_market_sentiment_api/models/polymarket_compare_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[ComparePolymarketStocksErrorBody](adanos_market_sentiment_api/errors/compare_polymarket_stocks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CompareLimitError](adanos_market_sentiment_api/models/compare_limit_error.py)</code> |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422ComparepolymarketstocksComparePolymarketStocks](adanos_market_sentiment_api/models/unions/response422_comparepolymarketstocks_compare_polymarket_stocks.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_polymarket_market_sentiment(*, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PolymarketMarketSentimentResponse, GetPolymarketMarketSentimentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one reading for all stock-related Polymarket activity: overall buzz, sentiment split, activity trend, breadth and the `drivers` behind it, ranked by `buzz_score`.

Here `buzz_score` compares overall Polymarket stock-market activity with its own trailing 90-day baseline:
- around `50` = normal market activity
- higher = more active than usual
- lower = quieter than usual

`trend` is flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market breadth and liquidity; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today).

Use `sentiment_score`, `bullish_pct` and `bearish_pct` for direction.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.polymarket_stocks.with_raw_response.get_polymarket_market_sentiment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolymarketMarketSentimentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolymarketMarketSentimentErrorBody
```

**Async**

```python
result = await async_client.polymarket_stocks.with_raw_response.get_polymarket_market_sentiment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolymarketMarketSentimentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolymarketMarketSentimentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[PolymarketMarketSentimentResponse](adanos_market_sentiment_api/models/polymarket_market_sentiment_response.py), [GetPolymarketMarketSentimentErrorBody](adanos_market_sentiment_api/errors/get_polymarket_market_sentiment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PolymarketMarketSentimentResponse](adanos_market_sentiment_api/models/polymarket_market_sentiment_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetPolymarketMarketSentimentErrorBody](adanos_market_sentiment_api/errors/get_polymarket_market_sentiment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetpolymarketmarketsentimentGetPolymarketMarketSentiment](adanos_market_sentiment_api/models/unions/response422_getpolymarketmarketsentiment_get_polymarket_market_sentiment.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_polymarket_stats(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PolymarketStatsResponse, GetPolymarketStatsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns high-level database coverage metrics for the Polymarket stock dataset.

Use this endpoint to understand how much market activity is indexed:
- total aggregated trade activity
- total distinct markets captured
- unique stock tickers with indexed Polymarket market rows
- currently open markets and tickers
- today's UTC trade activity, traded markets and traded tickers
- supported ticker count from the reference universe

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.polymarket_stocks.with_raw_response.get_polymarket_stats()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolymarketStatsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolymarketStatsErrorBody
```

**Async**

```python
result = await async_client.polymarket_stocks.with_raw_response.get_polymarket_stats()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolymarketStatsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolymarketStatsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[PolymarketStatsResponse](adanos_market_sentiment_api/models/polymarket_stats_response.py), [GetPolymarketStatsErrorBody](adanos_market_sentiment_api/errors/get_polymarket_stats_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PolymarketStatsResponse](adanos_market_sentiment_api/models/polymarket_stats_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetPolymarketStatsErrorBody](adanos_market_sentiment_api/errors/get_polymarket_stats_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_polymarket_stock(ticker: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PolymarketStockDetailResponse, GetPolymarketStockErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns Polymarket-based sentiment and activity for one stock ticker.

The response combines:
- Period metrics for the date window defined by `from`/`to`.
- Representative market-level evidence in `top_mentions`.
- A compact current market read in `pulse`.

**Fields:**
- `sentiment_score`, `bullish_pct`, `bearish_pct`: outcome-aware sentiment derived from Polymarket market prices and outcomes
- `buzz_score`: normalized activity score for the selected period; both bullish and bearish activity can increase buzz
- `trend`: recent flow momentum, comparing the current 3 UTC days with the previous 3 UTC days using trades, volume, market breadth and liquidity; this is not stock price movement
- `trade_count`, `market_count`, `unique_traders`, `total_liquidity`: period activity, breadth, observed participation and liquidity
- `daily_trend`: daily activity and sentiment values for the selected window
- `top_mentions`: representative Polymarket markets behind the ticker-level signals, including market-level `sentiment_score` and `buzz_score`
- `pulse`: compact current interpretation from the latest stored open-market snapshots

**Notes:**
- `pulse` describes the current state and does not repeat the aggregate fields. Use `top_mentions` for concrete market examples.
- `top_mentions` includes only markets observed active/open in the selected period; ranking prioritizes outcome-aware directional evidence, keeps opposing signals visible when present, then uses trade count, market status, volume and liquidity as tie-breakers.
- Prices, volume and liquidity in `top_mentions` come from the selected in-period snapshot, not necessarily the latest live market state.
- `active` indicates whether the market is currently open, so older in-period evidence can now be inactive, resolved or expired.
- `market_status` can be `tradable`, `open`, `resolved`, `expired` or `inactive`.
- For windows longer than snapshot retention, aggregate metrics still come from daily aggregates, while `top_mentions` is limited to retained market snapshots.
- `ticker` is an Instrument Graph key: a stock's company key (`SKHY` for SK hynix, `BNY`), an ETF's product key (`EWG`). Use `/search` to find a key by name or listing symbol.
- Returns `200` with `found: false` when the key is a Graph key but this service has no qualifying data in the requested window. Returns `404` when the key is not a Graph key, including keys used before the Graph switch (for example `BK`, `DAX`); there is no fallback or redirect. Returns `503` when the key lookup is unavailable.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.polymarket_stocks.with_raw_response.get_polymarket_stock("AAPL")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolymarketStockDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolymarketStockErrorBody
```

**Async**

```python
result = await async_client.polymarket_stocks.with_raw_response.get_polymarket_stock("AAPL")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolymarketStockDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolymarketStockErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ticker</code> | <code>str</code> | Instrument Graph key, case-insensitive: the company key for a stock (AAPL, BNY, BRK, SKHY), the product key for an ETF (SPY, EWG). 1-32 ASCII letters/digits with an optional documented venue suffix (SAP.DE). Share classes (BRK.A, BRK-B), cashtags and unknown suffixes return 422; other keys that are not Graph keys return 404. Listing aliases and keys used before the Graph switch are not accepted; use `/search` to find a company's key. |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[PolymarketStockDetailResponse](adanos_market_sentiment_api/models/polymarket_stock_detail_response.py), [GetPolymarketStockErrorBody](adanos_market_sentiment_api/errors/get_polymarket_stock_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PolymarketStockDetailResponse](adanos_market_sentiment_api/models/polymarket_stock_detail_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetPolymarketStockErrorBody](adanos_market_sentiment_api/errors/get_polymarket_stock_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>[UnsupportedAssetError](adanos_market_sentiment_api/models/unsupported_asset_error.py)</code> |
| 422 | <code>[Response422GetpolymarketstockGetPolymarketStock](adanos_market_sentiment_api/models/unions/response422_getpolymarketstock_get_polymarket_stock.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_polymarket_stock_raw_mentions(ticker: str, *, from_: Date | None = None, to: Date | None = None, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PolymarketRawMentionsResponse, GetPolymarketStockRawMentionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns raw Polymarket market snapshot rows for a specific ticker within the live raw-data retention window.
**Professional account required.** Free and Hobby accounts cannot use this endpoint.

**Use this endpoint when you need:**
- original market questions, prices, liquidity, volume, trade counters and timestamps
- outcome-aware market price sentiment for individual snapshot rows
- repeated snapshots for the same market over time

**Notes:**
- Use `from` and `to` for explicit UTC date windows
- Results are ordered newest first and support deterministic `offset` + `limit` pagination
- Graph keys with no rows return `200` with `results=[]`
- keys that are not Graph keys return `404`, regardless of the requested window or offset; `503` when the key lookup is unavailable
- The same `condition_id` can appear multiple times across different `fetched_at` snapshots
- `active` indicates whether the market is currently open, using the latest stored state for that `condition_id`; `market_status` compactly distinguishes `tradable`, `open`, `resolved`, `expired` and `inactive`
- `buy_trades` and `sell_trades` are activity counters, not bullish/bearish sentiment

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.polymarket_stocks.with_raw_response.get_polymarket_stock_raw_mentions("TSLA", limit=50, offset=0)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolymarketRawMentionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolymarketStockRawMentionsErrorBody
```

**Async**

```python
result = await async_client.polymarket_stocks.with_raw_response.get_polymarket_stock_raw_mentions(
    "TSLA", limit=50, offset=0
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolymarketRawMentionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolymarketStockRawMentionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ticker</code> | <code>str</code> | Instrument Graph key, case-insensitive: the company key for a stock (AAPL, BNY, BRK, SKHY), the product key for an ETF (SPY, EWG). 1-32 ASCII letters/digits with an optional documented venue suffix (SAP.DE). Share classes (BRK.A, BRK-B), cashtags and unknown suffixes return 422; other keys that are not Graph keys return 404. Listing aliases and keys used before the Graph switch are not accepted; use `/search` to find a company's key. |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of raw Polymarket snapshot rows to return<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | Number of raw mention rows to skip for offset-based pagination.<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[PolymarketRawMentionsResponse](adanos_market_sentiment_api/models/polymarket_raw_mentions_response.py), [GetPolymarketStockRawMentionsErrorBody](adanos_market_sentiment_api/errors/get_polymarket_stock_raw_mentions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PolymarketRawMentionsResponse](adanos_market_sentiment_api/models/polymarket_raw_mentions_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetPolymarketStockRawMentionsErrorBody](adanos_market_sentiment_api/errors/get_polymarket_stock_raw_mentions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>[UnsupportedAssetError](adanos_market_sentiment_api/models/unsupported_asset_error.py)</code> |
| 422 | <code>[Response422GetpolymarketstockrawmentionsGetPolymarketStockRawMentions](adanos_market_sentiment_api/models/unions/response422_getpolymarketstockrawmentions_get_polymarket_stock_raw_mentions.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_polymarket_trending_countries(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[PolymarketTrendingCountry], GetPolymarketTrendingCountriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the countries with the strongest aggregated Polymarket prediction-market activity in the selected period, ranked by `buzz_score`.

**Includes:**
- `buzz_score`: normalized 0-100 activity score used for ranking
- `trend`: flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market breadth and liquidity; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `trade_count`, `market_count`, `unique_traders`, `total_liquidity`: activity, breadth, observed participation and liquidity signals
- `sentiment_score`, `bullish_pct`, `bearish_pct`: outcome-aware market sentiment signals
- `top_tickers`: up to 5 tickers driving the country result

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.polymarket_stocks.with_raw_response.get_polymarket_trending_countries(limit=20, offset=0)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[PolymarketTrendingCountry]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolymarketTrendingCountriesErrorBody
```

**Async**

```python
result = await async_client.polymarket_stocks.with_raw_response.get_polymarket_trending_countries(limit=20, offset=0)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[PolymarketTrendingCountry]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolymarketTrendingCountriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum countries to return<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Number of items to skip<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;list&#91;[PolymarketTrendingCountry](adanos_market_sentiment_api/models/polymarket_trending_country.py)&#93;, [GetPolymarketTrendingCountriesErrorBody](adanos_market_sentiment_api/errors/get_polymarket_trending_countries_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[PolymarketTrendingCountry](adanos_market_sentiment_api/models/polymarket_trending_country.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetPolymarketTrendingCountriesErrorBody](adanos_market_sentiment_api/errors/get_polymarket_trending_countries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetpolymarkettrendingcountriesGetPolymarketTrendingCountries](adanos_market_sentiment_api/models/unions/response422_getpolymarkettrendingcountries_get_polymarket_trending_countries.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_polymarket_trending_sectors(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[PolymarketTrendingSector], GetPolymarketTrendingSectorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the sectors with the strongest aggregated Polymarket prediction-market activity in the selected period, ranked by `buzz_score`.

**Includes:**
- `buzz_score`: normalized 0-100 activity score used for ranking
- `trend`: flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market breadth and liquidity; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `trade_count`, `market_count`, `unique_traders`, `total_liquidity`: activity, breadth, observed participation and liquidity signals
- `sentiment_score`, `bullish_pct`, `bearish_pct`: outcome-aware market sentiment signals
- `top_tickers`: up to 5 tickers driving the sector result

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.polymarket_stocks.with_raw_response.get_polymarket_trending_sectors(limit=20, offset=0)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[PolymarketTrendingSector]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolymarketTrendingSectorsErrorBody
```

**Async**

```python
result = await async_client.polymarket_stocks.with_raw_response.get_polymarket_trending_sectors(limit=20, offset=0)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[PolymarketTrendingSector]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolymarketTrendingSectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum sectors to return<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Number of items to skip<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;list&#91;[PolymarketTrendingSector](adanos_market_sentiment_api/models/polymarket_trending_sector.py)&#93;, [GetPolymarketTrendingSectorsErrorBody](adanos_market_sentiment_api/errors/get_polymarket_trending_sectors_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[PolymarketTrendingSector](adanos_market_sentiment_api/models/polymarket_trending_sector.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetPolymarketTrendingSectorsErrorBody](adanos_market_sentiment_api/errors/get_polymarket_trending_sectors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetpolymarkettrendingsectorsGetPolymarketTrendingSectors](adanos_market_sentiment_api/models/unions/response422_getpolymarkettrendingsectors_get_polymarket_trending_sectors.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_polymarket_trending_stocks(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, type_: TypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[PolymarketTrendingStock], GetPolymarketTrendingStocksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the stocks with the strongest Polymarket prediction-market activity in the selected period, ranked by `buzz_score`.

**Includes:**
- `buzz_score`: normalized 0-100 activity score used for ranking; bullish and bearish market activity can both rank highly
- `trend`: flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market breadth and liquidity; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `sentiment_score`, `bullish_pct`, `bearish_pct`: outcome-aware market sentiment signals
- `trade_count`, `market_count`, `unique_traders`, `total_liquidity`: activity, breadth, observed participation and liquidity signals
- `trend_history`: independent UTC-day buzz scores, oldest to newest; minimum 7 values. For a closed single-day window with an available final Daily score, the final value equals `buzz_score`; live and multi-day values can differ. Missing days are `0.0`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.polymarket_stocks.with_raw_response.get_polymarket_trending_stocks(limit=20, offset=0, type_=Type.STOCK)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[PolymarketTrendingStock]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolymarketTrendingStocksErrorBody
```

**Async**

```python
result = await async_client.polymarket_stocks.with_raw_response.get_polymarket_trending_stocks(
    limit=20, offset=0, type_=Type.STOCK
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[PolymarketTrendingStock]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolymarketTrendingStocksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum stocks to return<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Number of items to skip<br>**Default**: <code>0</code> |
| <code>type_</code> | <code>[TypeOrStr](adanos_market_sentiment_api/models/enums/type.py) \| None</code> | Filter by asset type. Omit or use 'all' for all assets.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;list&#91;[PolymarketTrendingStock](adanos_market_sentiment_api/models/polymarket_trending_stock.py)&#93;, [GetPolymarketTrendingStocksErrorBody](adanos_market_sentiment_api/errors/get_polymarket_trending_stocks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[PolymarketTrendingStock](adanos_market_sentiment_api/models/polymarket_trending_stock.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetPolymarketTrendingStocksErrorBody](adanos_market_sentiment_api/errors/get_polymarket_trending_stocks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetpolymarkettrendingstocksGetPolymarketTrendingStocks](adanos_market_sentiment_api/models/unions/response422_getpolymarkettrendingstocks_get_polymarket_trending_stocks.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_polymarket_stocks(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PolymarketSearchResponse, SearchPolymarketStocksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search the Instrument Graph's stocks and ETFs by key, company name, alias or listing symbol, then enrich the matches with Polymarket activity. `ticker` is the Graph key every Polymarket endpoint accepts (a stock's company key, an ETF's product key); a listing symbol such as `HXSCL` finds its company here but is not accepted by other endpoints. Results prioritize exact key matches first, then prefixes, then name/alias matches, with Polymarket trade counts breaking ties, and include a compact `summary` block for the last 7 UTC calendar days.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.polymarket_stocks.with_raw_response.search_polymarket_stocks("tesla", limit=20)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolymarketSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchPolymarketStocksErrorBody
```

**Async**

```python
result = await async_client.polymarket_stocks.with_raw_response.search_polymarket_stocks("tesla", limit=20)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PolymarketSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchPolymarketStocksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>q</code> | <code>str</code> | Search query (minimum 2 non-$ characters after trimming) |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results to return<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[PolymarketSearchResponse](adanos_market_sentiment_api/models/polymarket_search_response.py), [SearchPolymarketStocksErrorBody](adanos_market_sentiment_api/errors/search_polymarket_stocks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PolymarketSearchResponse](adanos_market_sentiment_api/models/polymarket_search_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[SearchPolymarketStocksErrorBody](adanos_market_sentiment_api/errors/search_polymarket_stocks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 422 | <code>[Response422SearchpolymarketstocksSearchPolymarketStocks](adanos_market_sentiment_api/models/unions/response422_searchpolymarketstocks_search_polymarket_stocks.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RedditCrypto

> Source: [RedditCrypto](adanos_market_sentiment_api/apis/reddit_crypto.py)

<details>
<summary><code>def compare_reddit_crypto_tokens(symbols: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CryptoCompareResponse, CompareRedditCryptoTokensErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Compare up to 10 crypto symbols side by side over the same UTC calendar-day period.

Use it for watchlists: one compact row per symbol.
Results are sorted by `buzz_score` descending and include attributed `mentions`, `trend`, `trend_history`, `unique_posts`, `subreddit_count`, `sentiment_score`, `bullish_pct`, `bearish_pct` and `total_upvotes`.
`trend` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today).
Each requested symbol gets one row. Symbols without activity in the period, including unsupported ones, return zeroed metrics. Unsupported symbols have no name; use `/search` to check support.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_crypto.with_raw_response.compare_reddit_crypto_tokens("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoCompareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompareRedditCryptoTokensErrorBody
```

**Async**

```python
result = await async_client.reddit_crypto.with_raw_response.compare_reddit_crypto_tokens("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoCompareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompareRedditCryptoTokensErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbols</code> | <code>str</code> | Comma-separated symbols (e.g., BTC,ETH,SOL) |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[CryptoCompareResponse](adanos_market_sentiment_api/models/crypto_compare_response.py), [CompareRedditCryptoTokensErrorBody](adanos_market_sentiment_api/errors/compare_reddit_crypto_tokens_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CryptoCompareResponse](adanos_market_sentiment_api/models/crypto_compare_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[CompareRedditCryptoTokensErrorBody](adanos_market_sentiment_api/errors/compare_reddit_crypto_tokens_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CompareLimitError](adanos_market_sentiment_api/models/compare_limit_error.py)</code> |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422CompareredditcryptotokensCompareRedditCryptoTokens](adanos_market_sentiment_api/models/unions/response422_compareredditcryptotokens_compare_reddit_crypto_tokens.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api(symbols: str, *, from_: Date | None = None, to: Date | None = None, days: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CryptoCompareResponse, CompareRedditCryptoTokensAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Compare up to 10 crypto symbols side by side over the same UTC calendar-day period.

Use it when you already know the symbols and want a compact ranked table instead of full detail reports.
Results are sorted by `buzz_score` descending and include attributed `mentions`, `trend`, `trend_history`, `unique_posts`, `subreddit_count`, `sentiment_score`, `bullish_pct`, `bearish_pct` and `total_upvotes`.
`trend` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_crypto.with_raw_response.compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoCompareResponse
    case Failure(error=error):
        # TODO: Handle 'error' of type
        # CompareRedditCryptoTokensAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
        ...
```

**Async**

```python
result = await async_client.reddit_crypto.with_raw_response.compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoCompareResponse
    case Failure(error=error):
        # TODO: Handle 'error' of type
        # CompareRedditCryptoTokensAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
        ...
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbols</code> | <code>str</code> | Comma-separated symbols (e.g., BTC,ETH,SOL) |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>days</code> | <code>int \| None</code> | Deprecated v1 compatibility shorthand. Prefer `from` and `to` for reproducible UTC date windows.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[CryptoCompareResponse](adanos_market_sentiment_api/models/crypto_compare_response.py), [CompareRedditCryptoTokensAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody](adanos_market_sentiment_api/errors/compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CryptoCompareResponse](adanos_market_sentiment_api/models/crypto_compare_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[CompareRedditCryptoTokensAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody](adanos_market_sentiment_api/errors/compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CompareLimitError](adanos_market_sentiment_api/models/compare_limit_error.py)</code> |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422CompareredditcryptotokensCompareRedditCryptoTokens](adanos_market_sentiment_api/models/unions/response422_compareredditcryptotokens_compare_reddit_crypto_tokens.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reddit_crypto_market_sentiment(*, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CryptoMarketSentimentResponse, GetRedditCryptoMarketSentimentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one reading for all Reddit crypto discussion: overall buzz, sentiment split, activity trend, breadth and the `drivers` behind it, ranked by `buzz_score`.

Here `buzz_score` compares overall Reddit crypto discussion with its own trailing 90-day baseline:
- around `50` = normal Reddit crypto activity
- higher = more active than usual
- lower = quieter than usual

`trend` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today).

Use `sentiment_score`, `bullish_pct` and `bearish_pct` for direction.

`mentions` includes inherited thread-context mentions. Use raw `/mentions` without
`include_inherited` for explicit-only rows.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_crypto.with_raw_response.get_reddit_crypto_market_sentiment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoMarketSentimentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRedditCryptoMarketSentimentErrorBody
```

**Async**

```python
result = await async_client.reddit_crypto.with_raw_response.get_reddit_crypto_market_sentiment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoMarketSentimentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRedditCryptoMarketSentimentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[CryptoMarketSentimentResponse](adanos_market_sentiment_api/models/crypto_market_sentiment_response.py), [GetRedditCryptoMarketSentimentErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_market_sentiment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CryptoMarketSentimentResponse](adanos_market_sentiment_api/models/crypto_market_sentiment_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetRedditCryptoMarketSentimentErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_market_sentiment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetredditcryptomarketsentimentGetRedditCryptoMarketSentiment](adanos_market_sentiment_api/models/unions/response422_getredditcryptomarketsentiment_get_reddit_crypto_market_sentiment.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api(*, from_: Date | None = None, to: Date | None = None, days: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CryptoMarketSentimentResponse, GetRedditCryptoMarketSentimentAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the service-level Reddit Crypto market sentiment snapshot across all tracked assets when you want a single Reddit-Crypto-wide market state instead of per-asset rankings.
It includes service-wide buzz, sentiment split, activity trend, breadth metrics and the top drivers by current `buzz_score`.

`buzz_score` here means relative Reddit Crypto market heat, not pure bullishness.
It measures how hot overall Reddit crypto discussion is versus Reddit Crypto's own trailing 90-day baseline:
- around `50` = normal Reddit crypto activity
- higher = more active than usual
- lower = quieter than usual

`trend` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today).

Use `sentiment_score`, `bullish_pct` and `bearish_pct` for direction.

`mentions` includes inherited thread-context mentions. Use raw `/mentions` without
`include_inherited` for explicit-only rows.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_crypto.with_raw_response.get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoMarketSentimentResponse
    case Failure(error=error):
        # TODO: Handle 'error' of type
        # GetRedditCryptoMarketSentimentAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
        ...
```

**Async**

```python
result = await async_client.reddit_crypto.with_raw_response.get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoMarketSentimentResponse
    case Failure(error=error):
        # TODO: Handle 'error' of type
        # GetRedditCryptoMarketSentimentAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
        ...
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>days</code> | <code>int \| None</code> | Deprecated v1 compatibility shorthand. Prefer `from` and `to` for reproducible UTC date windows.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[CryptoMarketSentimentResponse](adanos_market_sentiment_api/models/crypto_market_sentiment_response.py), [GetRedditCryptoMarketSentimentAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CryptoMarketSentimentResponse](adanos_market_sentiment_api/models/crypto_market_sentiment_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetRedditCryptoMarketSentimentAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetredditcryptomarketsentimentGetRedditCryptoMarketSentiment](adanos_market_sentiment_api/models/unions/response422_getredditcryptomarketsentiment_get_reddit_crypto_market_sentiment.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reddit_crypto_stats(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CryptoStatsResponse, GetRedditCryptoStatsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns high-level Reddit Crypto dataset coverage metrics.

Includes:
- total mention rows stored
- number of distinct tracked symbols with data, exposed as `unique_tokens`
- today's UTC mention and distinct symbol counts, exposed as `unique_tokens_today`
- number of supported symbols, exposed as `supported_tokens`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_crypto.with_raw_response.get_reddit_crypto_stats()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoStatsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRedditCryptoStatsErrorBody
```

**Async**

```python
result = await async_client.reddit_crypto.with_raw_response.get_reddit_crypto_stats()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoStatsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRedditCryptoStatsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[CryptoStatsResponse](adanos_market_sentiment_api/models/crypto_stats_response.py), [GetRedditCryptoStatsErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_stats_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CryptoStatsResponse](adanos_market_sentiment_api/models/crypto_stats_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetRedditCryptoStatsErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_stats_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reddit_crypto_token(symbol: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CryptoTokenSentiment, GetRedditCryptoTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the Reddit report for one crypto symbol.

**Includes:**
- `buzz_score`: normalized Reddit activity score for the selected period
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals
- `mentions`, `unique_posts`, `subreddit_count`, `total_upvotes`: attributed volume and engagement signals, including inherited thread-context mentions
- `daily_trend`: daily Reddit activity and sentiment values
- `top_mentions`: representative high-engagement Reddit posts or comments from the selected period

Returns `200` with `found: false` when the symbol is supported but this service
has no qualifying data in the requested window. Returns `404` only when the
symbol is unsupported.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_crypto.with_raw_response.get_reddit_crypto_token("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoTokenSentiment
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRedditCryptoTokenErrorBody
```

**Async**

```python
result = await async_client.reddit_crypto.with_raw_response.get_reddit_crypto_token("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoTokenSentiment
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRedditCryptoTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Crypto symbol (e.g., BTC, $ETH, SOL) |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[CryptoTokenSentiment](adanos_market_sentiment_api/models/crypto_token_sentiment.py), [GetRedditCryptoTokenErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_token_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CryptoTokenSentiment](adanos_market_sentiment_api/models/crypto_token_sentiment.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetRedditCryptoTokenErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>[UnsupportedAssetError](adanos_market_sentiment_api/models/unsupported_asset_error.py)</code> |
| 422 | <code>[Response422GetredditcryptotokenGetRedditCryptoToken](adanos_market_sentiment_api/models/unions/response422_getredditcryptotoken_get_reddit_crypto_token.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reddit_crypto_token_mentions(symbol: str, *, from_: Date | None = None, to: Date | None = None, limit: int | None = 50, offset: int | None = 0, include_inherited: bool | None = False, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CryptoRawMentionsResponse, GetRedditCryptoTokenMentionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns raw Reddit mention rows for a specific crypto symbol within the live raw-data retention window.
**Professional account required.** Free and Hobby accounts cannot use this endpoint.

**Use this endpoint when you need:**
- post/comment-level snippets
- original timestamps
- inherited-context filtering

**Notes:**
- Use `from` and `to` for explicit UTC date windows
- Results are ordered newest first and support deterministic `offset` + `limit` pagination
- `include_inherited=false` by default
- empty result sets return `200` with `results=[]`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_crypto.with_raw_response.get_reddit_crypto_token_mentions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoRawMentionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRedditCryptoTokenMentionsErrorBody
```

**Async**

```python
result = await async_client.reddit_crypto.with_raw_response.get_reddit_crypto_token_mentions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoRawMentionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRedditCryptoTokenMentionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Crypto symbol (e.g., BTC, $ETH, SOL) |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of raw mentions to return<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | Number of raw mention rows to skip for offset-based pagination.<br>**Default**: <code>0</code> |
| <code>include_inherited</code> | <code>bool \| None</code> | Include inherited thread-context mentions in addition to direct symbol matches<br>**Default**: <code>False</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[CryptoRawMentionsResponse](adanos_market_sentiment_api/models/crypto_raw_mentions_response.py), [GetRedditCryptoTokenMentionsErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_token_mentions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CryptoRawMentionsResponse](adanos_market_sentiment_api/models/crypto_raw_mentions_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetRedditCryptoTokenMentionsErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_token_mentions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetredditcryptotokenmentionsGetRedditCryptoTokenMentions](adanos_market_sentiment_api/models/unions/response422_getredditcryptotokenmentions_get_reddit_crypto_token_mentions.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api(symbol: str, *, from_: Date | None = None, to: Date | None = None, days: int | None = None, limit: int | None = 50, offset: int | None = 0, include_inherited: bool | None = False, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CryptoRawMentionsResponse, GetRedditCryptoTokenMentionsAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns raw Reddit mention rows for a specific crypto symbol within the live raw-data retention window.
**Professional account required.** Free and Hobby accounts cannot use this endpoint.

**Use this endpoint when you need:**
- post/comment-level snippets
- original timestamps
- inherited-context filtering

**Notes:**
- Use `from` and `to` for explicit UTC date windows
- Results are ordered newest first and support deterministic `offset` + `limit` pagination
- `include_inherited=false` by default
- empty result sets return `200` with `results=[]`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_crypto.with_raw_response.get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoRawMentionsResponse
    case Failure(error=error):
        # TODO: Handle 'error' of type
        # GetRedditCryptoTokenMentionsAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
        ...
```

**Async**

```python
result = await async_client.reddit_crypto.with_raw_response.get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoRawMentionsResponse
    case Failure(error=error):
        # TODO: Handle 'error' of type
        # GetRedditCryptoTokenMentionsAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
        ...
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Crypto symbol (e.g., BTC, $ETH, SOL) |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>days</code> | <code>int \| None</code> | Deprecated v1 compatibility shorthand. Prefer `from` and `to` for reproducible UTC date windows.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of raw mentions to return<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | Number of raw mention rows to skip for offset-based pagination.<br>**Default**: <code>0</code> |
| <code>include_inherited</code> | <code>bool \| None</code> | Include inherited thread-context mentions in addition to direct symbol matches<br>**Default**: <code>False</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[CryptoRawMentionsResponse](adanos_market_sentiment_api/models/crypto_raw_mentions_response.py), [GetRedditCryptoTokenMentionsAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CryptoRawMentionsResponse](adanos_market_sentiment_api/models/crypto_raw_mentions_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetRedditCryptoTokenMentionsAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetredditcryptotokenmentionsGetRedditCryptoTokenMentions](adanos_market_sentiment_api/models/unions/response422_getredditcryptotokenmentions_get_reddit_crypto_token_mentions.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api(symbol: str, *, from_: Date | None = None, to: Date | None = None, days: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CryptoTokenSentiment, GetRedditCryptoTokenAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the detailed Reddit report for one crypto symbol.

**Includes:**
- `buzz_score`: normalized Reddit activity score for the selected period
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals
- `mentions`, `unique_posts`, `subreddit_count`, `total_upvotes`: attributed volume and engagement signals, including inherited thread-context mentions
- `daily_trend`: daily Reddit activity and sentiment values
- `top_mentions`: representative high-engagement Reddit posts or comments from the selected period

Returns `200` with `found: false` when the symbol is supported but this service
has no qualifying data in the requested window. Returns `404` only when the
symbol is unsupported.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_crypto.with_raw_response.get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoTokenSentiment
    case Failure(error=error):
        # TODO: Handle 'error' of type GetRedditCryptoTokenAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
        ...
```

**Async**

```python
result = await async_client.reddit_crypto.with_raw_response.get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoTokenSentiment
    case Failure(error=error):
        # TODO: Handle 'error' of type GetRedditCryptoTokenAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
        ...
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Crypto symbol (e.g., BTC, $ETH, SOL) |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>days</code> | <code>int \| None</code> | Deprecated v1 compatibility shorthand. Prefer `from` and `to` for reproducible UTC date windows.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[CryptoTokenSentiment](adanos_market_sentiment_api/models/crypto_token_sentiment.py), [GetRedditCryptoTokenAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CryptoTokenSentiment](adanos_market_sentiment_api/models/crypto_token_sentiment.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetRedditCryptoTokenAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>[UnsupportedAssetError](adanos_market_sentiment_api/models/unsupported_asset_error.py)</code> |
| 422 | <code>[Response422GetredditcryptotokenGetRedditCryptoToken](adanos_market_sentiment_api/models/unions/response422_getredditcryptotoken_get_reddit_crypto_token.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reddit_crypto_trending(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[CryptoTrendingToken], GetRedditCryptoTrendingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the crypto assets with the strongest Reddit discussion activity in the selected period, ranked by `buzz_score`.

**Includes:**
- `buzz_score`: normalized 0-100 activity score used for ranking
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals
- `mentions`, `unique_posts`, `subreddit_count`, `total_upvotes`: attributed volume and engagement signals, including inherited thread-context mentions
- `trend_history`: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value describes today so far and can differ from the selected-period `buzz_score`; missing days are `0.0`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_crypto.with_raw_response.get_reddit_crypto_trending()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[CryptoTrendingToken]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRedditCryptoTrendingErrorBody
```

**Async**

```python
result = await async_client.reddit_crypto.with_raw_response.get_reddit_crypto_trending()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[CryptoTrendingToken]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRedditCryptoTrendingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum tokens to return<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Pagination offset<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;list&#91;[CryptoTrendingToken](adanos_market_sentiment_api/models/crypto_trending_token.py)&#93;, [GetRedditCryptoTrendingErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_trending_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[CryptoTrendingToken](adanos_market_sentiment_api/models/crypto_trending_token.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetRedditCryptoTrendingErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_trending_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>Any</code> |
| 422 | <code>[Response422GetredditcryptotrendingGetRedditCryptoTrending](adanos_market_sentiment_api/models/unions/response422_getredditcryptotrending_get_reddit_crypto_trending.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api(*, from_: Date | None = None, to: Date | None = None, days: int | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[CryptoTrendingToken], GetRedditCryptoTrendingAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the crypto assets with the strongest Reddit discussion activity in the selected period, ranked by `buzz_score`.

**Includes:**
- `buzz_score`: normalized 0-100 activity score used for ranking
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals
- `mentions`, `unique_posts`, `subreddit_count`, `total_upvotes`: attributed volume and engagement signals, including inherited thread-context mentions
- `trend_history`: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value describes today so far and can differ from the selected-period `buzz_score`; missing days are `0.0`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_crypto.with_raw_response.get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[CryptoTrendingToken]
    case Failure(error=error):
        # TODO: Handle 'error' of type
        # GetRedditCryptoTrendingAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
        ...
```

**Async**

```python
result = await async_client.reddit_crypto.with_raw_response.get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[CryptoTrendingToken]
    case Failure(error=error):
        # TODO: Handle 'error' of type
        # GetRedditCryptoTrendingAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
        ...
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>days</code> | <code>int \| None</code> | Deprecated v1 compatibility shorthand. Prefer `from` and `to` for reproducible UTC date windows.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum tokens to return<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Pagination offset<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;list&#91;[CryptoTrendingToken](adanos_market_sentiment_api/models/crypto_trending_token.py)&#93;, [GetRedditCryptoTrendingAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[CryptoTrendingToken](adanos_market_sentiment_api/models/crypto_trending_token.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetRedditCryptoTrendingAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>Any</code> |
| 422 | <code>[Response422GetredditcryptotrendingGetRedditCryptoTrending](adanos_market_sentiment_api/models/unions/response422_getredditcryptotrending_get_reddit_crypto_trending.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_reddit_crypto(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CryptoSearchResponse, SearchRedditCryptoErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search known crypto assets by symbol, name or alias. Results prioritize exact symbol matches first, then prefixes, then name/alias matches and include a compact `summary` block for the last 7 UTC calendar days.
Summary `mentions` includes inherited thread-context mentions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_crypto.with_raw_response.search_reddit_crypto("some example string", limit=20)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchRedditCryptoErrorBody
```

**Async**

```python
result = await async_client.reddit_crypto.with_raw_response.search_reddit_crypto("some example string", limit=20)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchRedditCryptoErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>q</code> | <code>str</code> | Search query (minimum 2 non-$ characters after trimming) |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results to return<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[CryptoSearchResponse](adanos_market_sentiment_api/models/crypto_search_response.py), [SearchRedditCryptoErrorBody](adanos_market_sentiment_api/errors/search_reddit_crypto_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CryptoSearchResponse](adanos_market_sentiment_api/models/crypto_search_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[SearchRedditCryptoErrorBody](adanos_market_sentiment_api/errors/search_reddit_crypto_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 422 | <code>[Response422SearchredditcryptoSearchRedditCrypto](adanos_market_sentiment_api/models/unions/response422_searchredditcrypto_search_reddit_crypto.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_reddit_crypto1(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CryptoSearchResponse, SearchRedditCrypto1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search known crypto assets by symbol, name or alias. Results prioritize exact symbol matches first, then prefixes, then name/alias matches and include a compact `summary` block for the last 7 UTC calendar days.
Summary `mentions` includes inherited thread-context mentions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_crypto.with_raw_response.search_reddit_crypto1("some example string", limit=20)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchRedditCrypto1ErrorBody
```

**Async**

```python
result = await async_client.reddit_crypto.with_raw_response.search_reddit_crypto1("some example string", limit=20)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CryptoSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchRedditCrypto1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>q</code> | <code>str</code> | Search query (minimum 2 non-$ characters after trimming) |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results to return<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[CryptoSearchResponse](adanos_market_sentiment_api/models/crypto_search_response.py), [SearchRedditCrypto1ErrorBody](adanos_market_sentiment_api/errors/search_reddit_crypto1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CryptoSearchResponse](adanos_market_sentiment_api/models/crypto_search_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[SearchRedditCrypto1ErrorBody](adanos_market_sentiment_api/errors/search_reddit_crypto1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 422 | <code>[Response422SearchredditcryptoSearchRedditCrypto](adanos_market_sentiment_api/models/unions/response422_searchredditcrypto_search_reddit_crypto.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RedditStocks

> Source: [RedditStocks](adanos_market_sentiment_api/apis/reddit_stocks.py)

<details>
<summary><code>def compare_stocks(tickers: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CompareResponse, CompareStocksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Compare up to 10 stock or ETF tickers side by side over the same UTC calendar-day period.

Results are sorted by `buzz_score` descending and return the same core analytics used by
`/trending`: `buzz_score`, `trend`, `trend_history`, `mentions`, `unique_posts`,
`subreddit_count`, `sentiment_score`, `bullish_pct`, `bearish_pct` and `total_upvotes`.
`trend` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today).

Each requested ticker gets one row. Tickers without activity in the period, including unsupported ones, return zeroed metrics. Unsupported tickers have no company name; use `/search` to check support.

`mentions` includes inherited thread-context mentions. Use raw `/mentions` without
`include_inherited` for explicit-only rows.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_stocks.with_raw_response.compare_stocks("TSLA,NVDA,AMD")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CompareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompareStocksErrorBody
```

**Async**

```python
result = await async_client.reddit_stocks.with_raw_response.compare_stocks("TSLA,NVDA,AMD")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CompareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompareStocksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tickers</code> | <code>str</code> | Comma-separated list of ticker symbols (e.g., TSLA,NVDA,AMD) |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[CompareResponse](adanos_market_sentiment_api/models/compare_response.py), [CompareStocksErrorBody](adanos_market_sentiment_api/errors/compare_stocks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CompareResponse](adanos_market_sentiment_api/models/compare_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[CompareStocksErrorBody](adanos_market_sentiment_api/errors/compare_stocks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CompareLimitError](adanos_market_sentiment_api/models/compare_limit_error.py)</code> |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422ComparestocksCompareStocks](adanos_market_sentiment_api/models/unions/response422_comparestocks_compare_stocks.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reddit_market_sentiment(*, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RedditMarketSentimentResponse, GetRedditMarketSentimentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one reading for all Reddit stock discussion: overall buzz, sentiment split, activity trend, breadth and the `drivers` behind it, ranked by `buzz_score`.

Here `buzz_score` compares overall Reddit stock activity with its own trailing 90-day baseline:
- around `50` = normal Reddit market activity
- higher = more active than usual
- lower = quieter than usual

`trend` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today).

Use `sentiment_score`, `bullish_pct` and `bearish_pct` for direction.

`mentions` includes inherited thread-context mentions. Use raw `/mentions` without
`include_inherited` for explicit-only rows.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_stocks.with_raw_response.get_reddit_market_sentiment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RedditMarketSentimentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRedditMarketSentimentErrorBody
```

**Async**

```python
result = await async_client.reddit_stocks.with_raw_response.get_reddit_market_sentiment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RedditMarketSentimentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRedditMarketSentimentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[RedditMarketSentimentResponse](adanos_market_sentiment_api/models/reddit_market_sentiment_response.py), [GetRedditMarketSentimentErrorBody](adanos_market_sentiment_api/errors/get_reddit_market_sentiment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RedditMarketSentimentResponse](adanos_market_sentiment_api/models/reddit_market_sentiment_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetRedditMarketSentimentErrorBody](adanos_market_sentiment_api/errors/get_reddit_market_sentiment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetredditmarketsentimentGetRedditMarketSentiment](adanos_market_sentiment_api/models/unions/response422_getredditmarketsentiment_get_reddit_market_sentiment.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_stats(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RedditStatsResponse, GetStatsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns high-level Reddit stock dataset coverage metrics for questions like:
- how many stock mention rows are stored
- how many distinct tickers currently have Reddit data
- how many mention rows and distinct tickers are present today (UTC)
- how many supported tickers exist in the reference universe

Today's counters start at 00:00 UTC and include post, comment and inherited
thread-context mentions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_stocks.with_raw_response.get_stats()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RedditStatsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStatsErrorBody
```

**Async**

```python
result = await async_client.reddit_stocks.with_raw_response.get_stats()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RedditStatsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStatsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[RedditStatsResponse](adanos_market_sentiment_api/models/reddit_stats_response.py), [GetStatsErrorBody](adanos_market_sentiment_api/errors/get_stats_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RedditStatsResponse](adanos_market_sentiment_api/models/reddit_stats_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetStatsErrorBody](adanos_market_sentiment_api/errors/get_stats_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_stock_explanation(ticker: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StockExplanationResponse, GetStockExplanationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an AI-generated explanation for why a stock is trending on Reddit, based on recent mention data and sentiment. Explanations are cached for 6 hours.

**Includes:**
- `explanation`: 1-2 sentence summary of why the stock is trending
- `cached`: whether this was served from cache
- `generated_at`: when the explanation was generated
- `model`: the language model that wrote the explanation

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_stocks.with_raw_response.get_stock_explanation("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StockExplanationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStockExplanationErrorBody
```

**Async**

```python
result = await async_client.reddit_stocks.with_raw_response.get_stock_explanation("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StockExplanationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStockExplanationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ticker</code> | <code>str</code> | Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[StockExplanationResponse](adanos_market_sentiment_api/models/stock_explanation_response.py), [GetStockExplanationErrorBody](adanos_market_sentiment_api/errors/get_stock_explanation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StockExplanationResponse](adanos_market_sentiment_api/models/stock_explanation_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetStockExplanationErrorBody](adanos_market_sentiment_api/errors/get_stock_explanation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetstockexplanationGetStockExplanation](adanos_market_sentiment_api/models/unions/response422_getstockexplanation_get_stock_explanation.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| 503 | <code>Any</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_stock_raw_mentions(ticker: str, *, from_: Date | None = None, to: Date | None = None, limit: int | None = 50, offset: int | None = 0, include_inherited: bool | None = False, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RedditRawMentionsResponse, GetStockRawMentionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns raw mention rows for a specific stock ticker within the live raw-data retention window.
**Professional account required.** Free and Hobby accounts cannot use this endpoint.

**Use this endpoint when you need:**
- post/comment-level snippets
- original timestamps
- inherited-context filtering

**Notes:**
- Use `from` and `to` for explicit UTC date windows
- Results are ordered newest first and support deterministic `offset` + `limit` pagination
- `include_inherited=false` by default
- empty result sets return `200` with `results=[]`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_stocks.with_raw_response.get_stock_raw_mentions("some example string", limit=50, offset=0)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RedditRawMentionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStockRawMentionsErrorBody
```

**Async**

```python
result = await async_client.reddit_stocks.with_raw_response.get_stock_raw_mentions(
    "some example string", limit=50, offset=0
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RedditRawMentionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStockRawMentionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ticker</code> | <code>str</code> | Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME) |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of raw mention rows to return<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | Number of raw mention rows to skip for offset-based pagination.<br>**Default**: <code>0</code> |
| <code>include_inherited</code> | <code>bool \| None</code> | Include thread-context inherited mentions in addition to direct ticker mentions<br>**Default**: <code>False</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[RedditRawMentionsResponse](adanos_market_sentiment_api/models/reddit_raw_mentions_response.py), [GetStockRawMentionsErrorBody](adanos_market_sentiment_api/errors/get_stock_raw_mentions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RedditRawMentionsResponse](adanos_market_sentiment_api/models/reddit_raw_mentions_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetStockRawMentionsErrorBody](adanos_market_sentiment_api/errors/get_stock_raw_mentions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetstockrawmentionsGetStockRawMentions](adanos_market_sentiment_api/models/unions/response422_getstockrawmentions_get_stock_raw_mentions.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_stock_sentiment(ticker: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StockSentiment, GetStockSentimentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the Reddit report for one stock ticker.

**Includes:**
- `buzz_score`: normalized Reddit activity score for the selected period
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `sentiment_score`, `bullish_pct`, `bearish_pct`, `positive_count`, `negative_count`, `neutral_count`: directional sentiment signals
- `mentions`, `unique_posts`, `subreddit_count`, `total_upvotes`: attributed volume and engagement signals, including inherited thread-context mentions
- `daily_trend`: daily Reddit activity and sentiment values
- `top_mentions`: top explicit Reddit mentions from the selected period, ranked by upvotes
- `top_subreddits`: top subreddit contributors by attributed mention count

Use raw `/mentions` without `include_inherited` for explicit-only rows.

Returns `200` with `found: false` when the ticker is supported but this service
has no qualifying data in the requested window. Returns `404` only when the
ticker is unsupported.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_stocks.with_raw_response.get_stock_sentiment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StockSentiment
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStockSentimentErrorBody
```

**Async**

```python
result = await async_client.reddit_stocks.with_raw_response.get_stock_sentiment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StockSentiment
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStockSentimentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ticker</code> | <code>str</code> | Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME) |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[StockSentiment](adanos_market_sentiment_api/models/stock_sentiment.py), [GetStockSentimentErrorBody](adanos_market_sentiment_api/errors/get_stock_sentiment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StockSentiment](adanos_market_sentiment_api/models/stock_sentiment.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetStockSentimentErrorBody](adanos_market_sentiment_api/errors/get_stock_sentiment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>[UnsupportedAssetError](adanos_market_sentiment_api/models/unsupported_asset_error.py)</code> |
| 422 | <code>[Response422GetstocksentimentGetStockSentiment](adanos_market_sentiment_api/models/unions/response422_getstocksentiment_get_stock_sentiment.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trending_countries(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[TrendingCountry], GetTrendingCountriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the countries with the strongest aggregated Reddit stock discussion in the selected period, ranked by `buzz_score`.

**Includes:**
- `buzz_score`: normalized 0-100 activity score used for ranking
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `mentions`, `unique_tickers`, `subreddit_count`, `total_upvotes`: attributed volume and engagement signals, including inherited thread-context mentions
- `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals
- `top_tickers`: up to 5 tickers driving the country result
- `trend_history`: independent daily country buzz scores, oldest to newest; length is max(requested days, 7); the live final value describes today so far and can differ from period `buzz_score`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_stocks.with_raw_response.get_trending_countries(limit=10, offset=0)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[TrendingCountry]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrendingCountriesErrorBody
```

**Async**

```python
result = await async_client.reddit_stocks.with_raw_response.get_trending_countries(limit=10, offset=0)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[TrendingCountry]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrendingCountriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Number of items to skip for pagination<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;list&#91;[TrendingCountry](adanos_market_sentiment_api/models/trending_country.py)&#93;, [GetTrendingCountriesErrorBody](adanos_market_sentiment_api/errors/get_trending_countries_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[TrendingCountry](adanos_market_sentiment_api/models/trending_country.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetTrendingCountriesErrorBody](adanos_market_sentiment_api/errors/get_trending_countries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>Any</code> |
| 422 | <code>[Response422GettrendingcountriesGetTrendingCountries](adanos_market_sentiment_api/models/unions/response422_gettrendingcountries_get_trending_countries.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trending_sectors(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[TrendingSector], GetTrendingSectorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the sectors with the strongest aggregated Reddit stock discussion in the selected period, ranked by `buzz_score`.

**Includes:**
- `buzz_score`: normalized 0-100 activity score used for ranking
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `mentions`, `unique_tickers`, `subreddit_count`, `total_upvotes`: attributed volume and engagement signals, including inherited thread-context mentions
- `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals
- `top_tickers`: up to 5 tickers driving the sector result
- `trend_history`: independent daily sector buzz scores, oldest to newest; length is max(requested days, 7); the live final value describes today so far and can differ from period `buzz_score`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_stocks.with_raw_response.get_trending_sectors(limit=10, offset=0)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[TrendingSector]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrendingSectorsErrorBody
```

**Async**

```python
result = await async_client.reddit_stocks.with_raw_response.get_trending_sectors(limit=10, offset=0)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[TrendingSector]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrendingSectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Number of items to skip for pagination<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;list&#91;[TrendingSector](adanos_market_sentiment_api/models/trending_sector.py)&#93;, [GetTrendingSectorsErrorBody](adanos_market_sentiment_api/errors/get_trending_sectors_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[TrendingSector](adanos_market_sentiment_api/models/trending_sector.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetTrendingSectorsErrorBody](adanos_market_sentiment_api/errors/get_trending_sectors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>Any</code> |
| 422 | <code>[Response422GettrendingsectorsGetTrendingSectors](adanos_market_sentiment_api/models/unions/response422_gettrendingsectors_get_trending_sectors.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trending_stocks(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, type_: TypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[TrendingStock], GetTrendingStocksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the Reddit stocks with the strongest discussion activity in the selected period, ranked by `buzz_score`.

**Includes:**
- `buzz_score`: normalized 0-100 activity score used for ranking
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals
- `mentions`, `unique_posts`, `subreddit_count`, `total_upvotes`: attributed volume and engagement signals, including inherited thread-context mentions
- `trend_history`: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value describes today so far and can differ from the selected-period `buzz_score`; missing days are `0.0`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_stocks.with_raw_response.get_trending_stocks(limit=10, offset=0, type_=Type.STOCK)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[TrendingStock]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrendingStocksErrorBody
```

**Async**

```python
result = await async_client.reddit_stocks.with_raw_response.get_trending_stocks(limit=10, offset=0, type_=Type.STOCK)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[TrendingStock]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrendingStocksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Number of items to skip for pagination<br>**Default**: <code>0</code> |
| <code>type_</code> | <code>[TypeOrStr](adanos_market_sentiment_api/models/enums/type.py) \| None</code> | Filter by asset type. Omit or use 'all' for all assets.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;list&#91;[TrendingStock](adanos_market_sentiment_api/models/trending_stock.py)&#93;, [GetTrendingStocksErrorBody](adanos_market_sentiment_api/errors/get_trending_stocks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[TrendingStock](adanos_market_sentiment_api/models/trending_stock.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetTrendingStocksErrorBody](adanos_market_sentiment_api/errors/get_trending_stocks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>Any</code> |
| 422 | <code>[Response422GettrendingstocksGetTrendingStocks](adanos_market_sentiment_api/models/unions/response422_gettrendingstocks_get_trending_stocks.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_stocks(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchResponse, SearchStocksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search stocks by ticker, company name or alias. Results prioritize match relevance first (exact ticker matches, then prefixes, then name/alias matches) and include a compact summary block for the last 7 UTC calendar days. Summary mentions include inherited thread-context mentions; use raw /mentions without include_inherited for explicit-only rows.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reddit_stocks.with_raw_response.search_stocks("tesla", limit=20)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchStocksErrorBody
```

**Async**

```python
result = await async_client.reddit_stocks.with_raw_response.search_stocks("tesla", limit=20)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchStocksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>q</code> | <code>str</code> | Search query (minimum 2 non-$ characters after trimming) |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results to return<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[SearchResponse](adanos_market_sentiment_api/models/search_response.py), [SearchStocksErrorBody](adanos_market_sentiment_api/errors/search_stocks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchResponse](adanos_market_sentiment_api/models/search_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[SearchStocksErrorBody](adanos_market_sentiment_api/errors/search_stocks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 422 | <code>[Response422SearchstocksSearchStocks](adanos_market_sentiment_api/models/unions/response422_searchstocks_search_stocks.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## XTwitterStocks

> Source: [XTwitterStocks](adanos_market_sentiment_api/apis/x_twitter_stocks.py)

<details>
<summary><code>def compare_x_stocks(tickers: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[XCompareResponse, CompareXStocksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Compare up to 10 stocks side by side using X/Twitter metrics over the same UTC calendar-day period.

Use it for watchlists: one compact row per ticker.
Results are sorted by `buzz_score` descending and include `trend`, `trend_history`, `mentions`, `unique_tweets`, `sentiment_score`, `bullish_pct`, `bearish_pct` and `total_upvotes`.
`trend` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and author breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today).
Each requested ticker gets one row. Tickers without activity in the period, including unsupported ones, return zeroed metrics. Unsupported tickers have no company name; use `/search` to check support.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.x_twitter_stocks.with_raw_response.compare_x_stocks("TSLA,NVDA,AMD")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type XCompareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompareXStocksErrorBody
```

**Async**

```python
result = await async_client.x_twitter_stocks.with_raw_response.compare_x_stocks("TSLA,NVDA,AMD")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type XCompareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompareXStocksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tickers</code> | <code>str</code> | Comma-separated list of ticker symbols (e.g., TSLA,NVDA,AMD) |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[XCompareResponse](adanos_market_sentiment_api/models/x_compare_response.py), [CompareXStocksErrorBody](adanos_market_sentiment_api/errors/compare_x_stocks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[XCompareResponse](adanos_market_sentiment_api/models/x_compare_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[CompareXStocksErrorBody](adanos_market_sentiment_api/errors/compare_x_stocks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CompareLimitError](adanos_market_sentiment_api/models/compare_limit_error.py)</code> |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422ComparexstocksCompareXStocks](adanos_market_sentiment_api/models/unions/response422_comparexstocks_compare_x_stocks.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_x_market_sentiment(*, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[XMarketSentimentResponse, GetXMarketSentimentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one reading for all X/Twitter stock discussion: overall buzz, sentiment split, activity trend, breadth and the `drivers` behind it, ranked by `buzz_score`.

Here `buzz_score` compares overall X stock discussion with its own trailing 90-day baseline:
- around `50` = normal X market activity
- higher = more active than usual
- lower = quieter than usual

`trend` is activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and author breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today).

Use `sentiment_score`, `bullish_pct` and `bearish_pct` for direction.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.x_twitter_stocks.with_raw_response.get_x_market_sentiment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type XMarketSentimentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetXMarketSentimentErrorBody
```

**Async**

```python
result = await async_client.x_twitter_stocks.with_raw_response.get_x_market_sentiment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type XMarketSentimentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetXMarketSentimentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[XMarketSentimentResponse](adanos_market_sentiment_api/models/x_market_sentiment_response.py), [GetXMarketSentimentErrorBody](adanos_market_sentiment_api/errors/get_x_market_sentiment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[XMarketSentimentResponse](adanos_market_sentiment_api/models/x_market_sentiment_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetXMarketSentimentErrorBody](adanos_market_sentiment_api/errors/get_x_market_sentiment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetxmarketsentimentGetXMarketSentiment](adanos_market_sentiment_api/models/unions/response422_getxmarketsentiment_get_x_market_sentiment.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_x_stats(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[XStatsResponse, GetXStatsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns high-level coverage and freshness metrics for the X/Twitter dataset.

Includes:
- total X mentions in the database
- number of unique tickers with X mentions
- today's UTC X mention and distinct ticker counts
- supported ticker count from the reference universe

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.x_twitter_stocks.with_raw_response.get_x_stats()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type XStatsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetXStatsErrorBody
```

**Async**

```python
result = await async_client.x_twitter_stocks.with_raw_response.get_x_stats()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type XStatsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetXStatsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[XStatsResponse](adanos_market_sentiment_api/models/x_stats_response.py), [GetXStatsErrorBody](adanos_market_sentiment_api/errors/get_x_stats_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[XStatsResponse](adanos_market_sentiment_api/models/x_stats_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetXStatsErrorBody](adanos_market_sentiment_api/errors/get_x_stats_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_x_stock_explanation(ticker: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StockExplanationResponse, GetXStockExplanationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an AI-generated explanation for why a stock is trending on X/Twitter, anchored to tweet evidence with other platforms used only as cross-check context.

**Includes:**
- `explanation`: 1-2 sentence summary of why the stock is trending
- `cached`: whether this was served from cache
- `generated_at`: when the explanation was generated
- `model`: the language model that wrote the explanation

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.x_twitter_stocks.with_raw_response.get_x_stock_explanation("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StockExplanationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetXStockExplanationErrorBody
```

**Async**

```python
result = await async_client.x_twitter_stocks.with_raw_response.get_x_stock_explanation("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StockExplanationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetXStockExplanationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ticker</code> | <code>str</code> | Stock ticker symbol (e.g., TSLA, aapl, BRK.A, $GME) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[StockExplanationResponse](adanos_market_sentiment_api/models/stock_explanation_response.py), [GetXStockExplanationErrorBody](adanos_market_sentiment_api/errors/get_x_stock_explanation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StockExplanationResponse](adanos_market_sentiment_api/models/stock_explanation_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetXStockExplanationErrorBody](adanos_market_sentiment_api/errors/get_x_stock_explanation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetxstockexplanationGetXStockExplanation](adanos_market_sentiment_api/models/unions/response422_getxstockexplanation_get_x_stock_explanation.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| 503 | <code>Any</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_x_stock_raw_mentions(ticker: str, *, from_: Date | None = None, to: Date | None = None, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[XRawMentionsResponse, GetXStockRawMentionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns raw tweet rows for a specific ticker within the live raw-data retention window.
**Professional account required.** Free and Hobby accounts cannot use this endpoint.

**Use this endpoint when you need:**
- tweet-level snippets
- original timestamps
- engagement counters on the raw rows

**Notes:**
- Use `from` and `to` for explicit UTC date windows
- Results are ordered newest first and support deterministic `offset` + `limit` pagination
- empty result sets return `200` with `results=[]`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.x_twitter_stocks.with_raw_response.get_x_stock_raw_mentions("TSLA", limit=50, offset=0)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type XRawMentionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetXStockRawMentionsErrorBody
```

**Async**

```python
result = await async_client.x_twitter_stocks.with_raw_response.get_x_stock_raw_mentions("TSLA", limit=50, offset=0)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type XRawMentionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetXStockRawMentionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ticker</code> | <code>str</code> | Stock ticker symbol (e.g., TSLA, $AAPL, BRK.A) |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of raw tweet rows to return<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | Number of raw mention rows to skip for offset-based pagination.<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[XRawMentionsResponse](adanos_market_sentiment_api/models/x_raw_mentions_response.py), [GetXStockRawMentionsErrorBody](adanos_market_sentiment_api/errors/get_x_stock_raw_mentions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[XRawMentionsResponse](adanos_market_sentiment_api/models/x_raw_mentions_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetXStockRawMentionsErrorBody](adanos_market_sentiment_api/errors/get_x_stock_raw_mentions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetxstockrawmentionsGetXStockRawMentions](adanos_market_sentiment_api/models/unions/response422_getxstockrawmentions_get_x_stock_raw_mentions.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_x_stock_sentiment(ticker: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[XStockDetailResponse, GetXStockSentimentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the X/Twitter report for one stock ticker.

**Includes:**
- `buzz_score`: normalized X/Twitter activity score for the selected period
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and author breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals
- `mentions`, `unique_tweets`, `total_upvotes`: volume and engagement signals
- `daily_trend`: daily X/Twitter activity and sentiment values
- `top_tweets`: representative high-engagement tweets from the selected period

Returns `200` with `found: false` when the ticker is supported but this service
has no qualifying data in the requested window. Returns `404` only when the
ticker is unsupported.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.x_twitter_stocks.with_raw_response.get_x_stock_sentiment("TSLA")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type XStockDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetXStockSentimentErrorBody
```

**Async**

```python
result = await async_client.x_twitter_stocks.with_raw_response.get_x_stock_sentiment("TSLA")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type XStockDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetXStockSentimentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ticker</code> | <code>str</code> | Stock ticker symbol (e.g., TSLA, $AAPL, BRK.A) |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[XStockDetailResponse](adanos_market_sentiment_api/models/x_stock_detail_response.py), [GetXStockSentimentErrorBody](adanos_market_sentiment_api/errors/get_x_stock_sentiment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[XStockDetailResponse](adanos_market_sentiment_api/models/x_stock_detail_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetXStockSentimentErrorBody](adanos_market_sentiment_api/errors/get_x_stock_sentiment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 404 | <code>[UnsupportedAssetError](adanos_market_sentiment_api/models/unsupported_asset_error.py)</code> |
| 422 | <code>[Response422GetxstocksentimentGetXStockSentiment](adanos_market_sentiment_api/models/unions/response422_getxstocksentiment_get_x_stock_sentiment.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_x_trending_countries(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[XTrendingCountry], GetXTrendingCountriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the countries with the strongest aggregated X/Twitter stock discussion in the selected period, ranked by `buzz_score`.

**Includes:**
- `buzz_score`: normalized 0-100 activity score used for ranking
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and author breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `mentions`, `unique_tickers`, `total_upvotes`: volume and engagement signals
- `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals
- `top_tickers`: up to 5 tickers driving the country result
- `trend_history`: independent daily country buzz scores, oldest to newest; length is max(requested days, 7); the live final value describes today so far and can differ from period `buzz_score`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.x_twitter_stocks.with_raw_response.get_x_trending_countries(limit=10, offset=0)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[XTrendingCountry]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetXTrendingCountriesErrorBody
```

**Async**

```python
result = await async_client.x_twitter_stocks.with_raw_response.get_x_trending_countries(limit=10, offset=0)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[XTrendingCountry]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetXTrendingCountriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Number of items to skip for pagination<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;list&#91;[XTrendingCountry](adanos_market_sentiment_api/models/x_trending_country.py)&#93;, [GetXTrendingCountriesErrorBody](adanos_market_sentiment_api/errors/get_x_trending_countries_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[XTrendingCountry](adanos_market_sentiment_api/models/x_trending_country.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetXTrendingCountriesErrorBody](adanos_market_sentiment_api/errors/get_x_trending_countries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetxtrendingcountriesGetXTrendingCountries](adanos_market_sentiment_api/models/unions/response422_getxtrendingcountries_get_x_trending_countries.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_x_trending_sectors(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[XTrendingSector], GetXTrendingSectorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the sectors with the strongest aggregated X/Twitter stock discussion in the selected period, ranked by `buzz_score`.

**Includes:**
- `buzz_score`: normalized 0-100 activity score used for ranking
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and author breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `mentions`, `unique_tickers`, `total_upvotes`: volume and engagement signals
- `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals
- `top_tickers`: up to 5 tickers driving the sector result
- `trend_history`: independent daily sector buzz scores, oldest to newest; length is max(requested days, 7); the live final value describes today so far and can differ from period `buzz_score`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.x_twitter_stocks.with_raw_response.get_x_trending_sectors(limit=10, offset=0)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[XTrendingSector]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetXTrendingSectorsErrorBody
```

**Async**

```python
result = await async_client.x_twitter_stocks.with_raw_response.get_x_trending_sectors(limit=10, offset=0)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[XTrendingSector]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetXTrendingSectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Number of items to skip for pagination<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;list&#91;[XTrendingSector](adanos_market_sentiment_api/models/x_trending_sector.py)&#93;, [GetXTrendingSectorsErrorBody](adanos_market_sentiment_api/errors/get_x_trending_sectors_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[XTrendingSector](adanos_market_sentiment_api/models/x_trending_sector.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetXTrendingSectorsErrorBody](adanos_market_sentiment_api/errors/get_x_trending_sectors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetxtrendingsectorsGetXTrendingSectors](adanos_market_sentiment_api/models/unions/response422_getxtrendingsectors_get_x_trending_sectors.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_x_trending_stocks(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, type_: TypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[XTrendingStock], GetXTrendingStocksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the stocks with the strongest X/Twitter discussion activity in the selected period, ranked by `buzz_score`.

**Includes:**
- `buzz_score`: normalized 0-100 activity score used for ranking
- `trend`: activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, likes and author breadth; not price movement. For `from`/`to`, anchors at `to` (or now when `to` is today)
- `sentiment_score`, `bullish_pct`, `bearish_pct`: directional sentiment signals
- `mentions`, `unique_tweets`, `total_upvotes`: volume and engagement signals
- `trend_history`: independent UTC-day buzz scores, oldest to newest; minimum 7 values; the live final value describes today so far and can differ from the selected-period `buzz_score`; missing days are `0.0`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.x_twitter_stocks.with_raw_response.get_x_trending_stocks(limit=20, offset=0, type_=Type.STOCK)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[XTrendingStock]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetXTrendingStocksErrorBody
```

**Async**

```python
result = await async_client.x_twitter_stocks.with_raw_response.get_x_trending_stocks(
    limit=20, offset=0, type_=Type.STOCK
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[XTrendingStock]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetXTrendingStocksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>Date \| None</code> | Start date in YYYY-MM-DD. Inclusive UTC date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | End date in YYYY-MM-DD. Inclusive UTC date. Omit to use the current UTC date.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum stocks to return<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Number of items to skip for pagination<br>**Default**: <code>0</code> |
| <code>type_</code> | <code>[TypeOrStr](adanos_market_sentiment_api/models/enums/type.py) \| None</code> | Filter by asset type. Omit or use 'all' for all assets.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;list&#91;[XTrendingStock](adanos_market_sentiment_api/models/x_trending_stock.py)&#93;, [GetXTrendingStocksErrorBody](adanos_market_sentiment_api/errors/get_x_trending_stocks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[XTrendingStock](adanos_market_sentiment_api/models/x_trending_stock.py)&#93;</code> -- Successful Response

**On `Failure`**: `error` is <code>[GetXTrendingStocksErrorBody](adanos_market_sentiment_api/errors/get_x_trending_stocks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 403 | <code>[HistoricalLimitError](adanos_market_sentiment_api/models/historical_limit_error.py)</code> |
| 422 | <code>[Response422GetxtrendingstocksGetXTrendingStocks](adanos_market_sentiment_api/models/unions/response422_getxtrendingstocks_get_x_trending_stocks.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_x_stocks(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> ApiResult[XSearchResponse, SearchXStocksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search stocks by ticker, company name or alias in the X/Twitter universe. Results prioritize exact ticker matches first, then prefixes, then name/alias matches and include a compact `summary` block for the last 7 UTC calendar days.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.x_twitter_stocks.with_raw_response.search_x_stocks("tesla", limit=20)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type XSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchXStocksErrorBody
```

**Async**

```python
result = await async_client.x_twitter_stocks.with_raw_response.search_x_stocks("tesla", limit=20)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type XSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchXStocksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>q</code> | <code>str</code> | Search query (minimum 2 non-$ characters after trimming) |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results to return<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](adanos_market_sentiment_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](adanos_market_sentiment_api/core/results.py)&#91;[XSearchResponse](adanos_market_sentiment_api/models/x_search_response.py), [SearchXStocksErrorBody](adanos_market_sentiment_api/errors/search_x_stocks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[XSearchResponse](adanos_market_sentiment_api/models/x_search_response.py)</code> -- Successful Response

**On `Failure`**: `error` is <code>[SearchXStocksErrorBody](adanos_market_sentiment_api/errors/search_x_stocks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 503, 504 | <code>[ErrorResponse](adanos_market_sentiment_api/models/error_response.py)</code> |
| 422 | <code>[Response422SearchxstocksSearchXStocks](adanos_market_sentiment_api/models/unions/response422_searchxstocks_search_x_stocks.py)</code> |
| 429 | <code>[RateLimitError](adanos_market_sentiment_api/models/rate_limit_error.py)</code> |
| anything unmapped | <code>[RawError](adanos_market_sentiment_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

