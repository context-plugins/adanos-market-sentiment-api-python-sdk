# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AdanosMarketSentimentApiClient](adanos_market_sentiment_api/client.py)

## FinanceSentiment

> Source: [FinanceSentiment](adanos_market_sentiment_api/apis/finance_sentiment.py)

<details>
<summary><code>def analyze_sentiment_text(body: SentimentAnalyzeRequest | SentimentAnalyzeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> SentimentAnalyzeResponse</code></summary>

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
try:
    response = client.finance_sentiment.analyze_sentiment_text(
        SentimentAnalyzeRequest(text="TSLA looks like a short squeeze setup, loading calls")
    )
    # TODO: Handle 'response' of type SentimentAnalyzeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AnalyzeSentimentTextErrorBody
```

**Async**

```python
try:
    response = await async_client.finance_sentiment.analyze_sentiment_text(
        SentimentAnalyzeRequest(text="TSLA looks like a short squeeze setup, loading calls")
    )
    # TODO: Handle 'response' of type SentimentAnalyzeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AnalyzeSentimentTextErrorBody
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

**OnSuccess**: <code>[SentimentAnalyzeResponse](adanos_market_sentiment_api/models/sentiment_analyze_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[AnalyzeSentimentTextErrorBody](adanos_market_sentiment_api/errors/analyze_sentiment_text_error.py)&#93;</code>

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
<summary><code>def analyze_sentiment_text1(body: SentimentAnalyzeRequest | SentimentAnalyzeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> SentimentAnalyzeResponse</code></summary>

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
try:
    response = client.finance_sentiment.analyze_sentiment_text1(
        SentimentAnalyzeRequest(text="Apple beats earnings estimates and raises its dividend")
    )
    # TODO: Handle 'response' of type SentimentAnalyzeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AnalyzeSentimentText1ErrorBody
```

**Async**

```python
try:
    response = await async_client.finance_sentiment.analyze_sentiment_text1(
        SentimentAnalyzeRequest(text="Apple beats earnings estimates and raises its dividend")
    )
    # TODO: Handle 'response' of type SentimentAnalyzeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AnalyzeSentimentText1ErrorBody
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

**OnSuccess**: <code>[SentimentAnalyzeResponse](adanos_market_sentiment_api/models/sentiment_analyze_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[AnalyzeSentimentText1ErrorBody](adanos_market_sentiment_api/errors/analyze_sentiment_text1_error.py)&#93;</code>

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
<summary><code>def get_health(*, request_options: RequestOptionsOrDict | None = None) -> HealthResponse</code></summary>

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
try:
    response = client.health_check.get_health()
    # TODO: Handle 'response' of type HealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.health_check.get_health()
    # TODO: Handle 'response' of type HealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: <code>[HealthResponse](adanos_market_sentiment_api/models/health_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[RawError](adanos_market_sentiment_api/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_news_health(*, request_options: RequestOptionsOrDict | None = None) -> HealthResponse</code></summary>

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
try:
    response = client.health_check.get_news_health()
    # TODO: Handle 'response' of type HealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.health_check.get_news_health()
    # TODO: Handle 'response' of type HealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: <code>[HealthResponse](adanos_market_sentiment_api/models/health_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[RawError](adanos_market_sentiment_api/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_polymarket_health(*, request_options: RequestOptionsOrDict | None = None) -> PolymarketHealthResponse</code></summary>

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
try:
    response = client.health_check.get_polymarket_health()
    # TODO: Handle 'response' of type PolymarketHealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.health_check.get_polymarket_health()
    # TODO: Handle 'response' of type PolymarketHealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: <code>[PolymarketHealthResponse](adanos_market_sentiment_api/models/polymarket_health_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[RawError](adanos_market_sentiment_api/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reddit_crypto_health(*, request_options: RequestOptionsOrDict | None = None) -> CryptoHealthResponse</code></summary>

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
try:
    response = client.health_check.get_reddit_crypto_health()
    # TODO: Handle 'response' of type CryptoHealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.health_check.get_reddit_crypto_health()
    # TODO: Handle 'response' of type CryptoHealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: <code>[CryptoHealthResponse](adanos_market_sentiment_api/models/crypto_health_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[RawError](adanos_market_sentiment_api/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_root_health(*, request_options: RequestOptionsOrDict | None = None) -> RootHealthResponse</code></summary>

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
try:
    response = client.health_check.get_root_health()
    # TODO: Handle 'response' of type RootHealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRootHealthErrorBody
```

**Async**

```python
try:
    response = await async_client.health_check.get_root_health()
    # TODO: Handle 'response' of type RootHealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRootHealthErrorBody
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

**OnSuccess**: <code>[RootHealthResponse](adanos_market_sentiment_api/models/root_health_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetRootHealthErrorBody](adanos_market_sentiment_api/errors/get_root_health_error.py)&#93;</code>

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
<summary><code>def get_x_health(*, request_options: RequestOptionsOrDict | None = None) -> XHealthResponse</code></summary>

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
try:
    response = client.health_check.get_x_health()
    # TODO: Handle 'response' of type XHealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.health_check.get_x_health()
    # TODO: Handle 'response' of type XHealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: <code>[XHealthResponse](adanos_market_sentiment_api/models/x_health_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[RawError](adanos_market_sentiment_api/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## NewsStocks

> Source: [NewsStocks](adanos_market_sentiment_api/apis/news_stocks.py)

<details>
<summary><code>def compare_news_stocks(tickers: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> NewsCompareResponse</code></summary>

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
try:
    response = client.news_stocks.compare_news_stocks("some example string")
    # TODO: Handle 'response' of type NewsCompareResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CompareNewsStocksErrorBody
```

**Async**

```python
try:
    response = await async_client.news_stocks.compare_news_stocks("some example string")
    # TODO: Handle 'response' of type NewsCompareResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CompareNewsStocksErrorBody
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

**OnSuccess**: <code>[NewsCompareResponse](adanos_market_sentiment_api/models/news_compare_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[CompareNewsStocksErrorBody](adanos_market_sentiment_api/errors/compare_news_stocks_error.py)&#93;</code>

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
<summary><code>def compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(tickers: str, *, from_: Date | None = None, to: Date | None = None, days: int | None = None, request_options: RequestOptionsOrDict | None = None) -> NewsCompareResponse</code></summary>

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
try:
    response = client.news_stocks.compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(
        "some example string"
    )
    # TODO: Handle 'response' of type NewsCompareResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CompareNewsStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
```

**Async**

```python
try:
    response = await async_client.news_stocks.compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(
        "some example string"
    )
    # TODO: Handle 'response' of type NewsCompareResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CompareNewsStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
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

**OnSuccess**: <code>[NewsCompareResponse](adanos_market_sentiment_api/models/news_compare_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[CompareNewsStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/compare_news_stocks_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)&#93;</code>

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
<summary><code>def get_news_market_sentiment(*, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> NewsMarketSentimentResponse</code></summary>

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
try:
    response = client.news_stocks.get_news_market_sentiment()
    # TODO: Handle 'response' of type NewsMarketSentimentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNewsMarketSentimentErrorBody
```

**Async**

```python
try:
    response = await async_client.news_stocks.get_news_market_sentiment()
    # TODO: Handle 'response' of type NewsMarketSentimentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNewsMarketSentimentErrorBody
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

**OnSuccess**: <code>[NewsMarketSentimentResponse](adanos_market_sentiment_api/models/news_market_sentiment_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetNewsMarketSentimentErrorBody](adanos_market_sentiment_api/errors/get_news_market_sentiment_error.py)&#93;</code>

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
<summary><code>def get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(*, from_: Date | None = None, to: Date | None = None, days: int | None = None, request_options: RequestOptionsOrDict | None = None) -> NewsMarketSentimentResponse</code></summary>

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
try:
    response = client.news_stocks.get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api()
    # TODO: Handle 'response' of type NewsMarketSentimentResponse
except ApiError as e:
    # TODO: Handle 'e.error' of type GetNewsMarketSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
    ...
```

**Async**

```python
try:
    response = await async_client.news_stocks.get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api()
    # TODO: Handle 'response' of type NewsMarketSentimentResponse
except ApiError as e:
    # TODO: Handle 'e.error' of type GetNewsMarketSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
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

**OnSuccess**: <code>[NewsMarketSentimentResponse](adanos_market_sentiment_api/models/news_market_sentiment_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetNewsMarketSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/get_news_market_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)&#93;</code>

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
<summary><code>def get_news_stats(*, request_options: RequestOptionsOrDict | None = None) -> NewsStatsResponse</code></summary>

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
try:
    response = client.news_stocks.get_news_stats()
    # TODO: Handle 'response' of type NewsStatsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNewsStatsErrorBody
```

**Async**

```python
try:
    response = await async_client.news_stocks.get_news_stats()
    # TODO: Handle 'response' of type NewsStatsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNewsStatsErrorBody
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

**OnSuccess**: <code>[NewsStatsResponse](adanos_market_sentiment_api/models/news_stats_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetNewsStatsErrorBody](adanos_market_sentiment_api/errors/get_news_stats_error.py)&#93;</code>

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
<summary><code>def get_news_stock_explanation(ticker: str, *, request_options: RequestOptionsOrDict | None = None) -> StockExplanationResponse</code></summary>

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
try:
    response = client.news_stocks.get_news_stock_explanation("some example string")
    # TODO: Handle 'response' of type StockExplanationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNewsStockExplanationErrorBody
```

**Async**

```python
try:
    response = await async_client.news_stocks.get_news_stock_explanation("some example string")
    # TODO: Handle 'response' of type StockExplanationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNewsStockExplanationErrorBody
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

**OnSuccess**: <code>[StockExplanationResponse](adanos_market_sentiment_api/models/stock_explanation_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetNewsStockExplanationErrorBody](adanos_market_sentiment_api/errors/get_news_stock_explanation_error.py)&#93;</code>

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
<summary><code>def get_news_stock_explanation1(ticker: str, *, request_options: RequestOptionsOrDict | None = None) -> StockExplanationResponse</code></summary>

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
try:
    response = client.news_stocks.get_news_stock_explanation1("some example string")
    # TODO: Handle 'response' of type StockExplanationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNewsStockExplanation1ErrorBody
```

**Async**

```python
try:
    response = await async_client.news_stocks.get_news_stock_explanation1("some example string")
    # TODO: Handle 'response' of type StockExplanationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNewsStockExplanation1ErrorBody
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

**OnSuccess**: <code>[StockExplanationResponse](adanos_market_sentiment_api/models/stock_explanation_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetNewsStockExplanation1ErrorBody](adanos_market_sentiment_api/errors/get_news_stock_explanation1_error.py)&#93;</code>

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
<summary><code>def get_news_stock_mentions(ticker: str, *, from_: Date | None = None, to: Date | None = None, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> NewsRawMentionsResponse</code></summary>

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
try:
    response = client.news_stocks.get_news_stock_mentions("some example string")
    # TODO: Handle 'response' of type NewsRawMentionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNewsStockMentionsErrorBody
```

**Async**

```python
try:
    response = await async_client.news_stocks.get_news_stock_mentions("some example string")
    # TODO: Handle 'response' of type NewsRawMentionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNewsStockMentionsErrorBody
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

**OnSuccess**: <code>[NewsRawMentionsResponse](adanos_market_sentiment_api/models/news_raw_mentions_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetNewsStockMentionsErrorBody](adanos_market_sentiment_api/errors/get_news_stock_mentions_error.py)&#93;</code>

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
<summary><code>def get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api(ticker: str, *, from_: Date | None = None, to: Date | None = None, days: int | None = None, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> NewsRawMentionsResponse</code></summary>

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
try:
    response = client.news_stocks.get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api(
        "some example string"
    )
    # TODO: Handle 'response' of type NewsRawMentionsResponse
except ApiError as e:
    # TODO: Handle 'e.error' of type GetNewsStockMentionsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
    ...
```

**Async**

```python
try:
    response = await async_client.news_stocks.get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api(
        "some example string"
    )
    # TODO: Handle 'response' of type NewsRawMentionsResponse
except ApiError as e:
    # TODO: Handle 'e.error' of type GetNewsStockMentionsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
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

**OnSuccess**: <code>[NewsRawMentionsResponse](adanos_market_sentiment_api/models/news_raw_mentions_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetNewsStockMentionsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/get_news_stock_mentions_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)&#93;</code>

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
<summary><code>def get_news_stock_sentiment(ticker: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> NewsStockSentiment</code></summary>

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
try:
    response = client.news_stocks.get_news_stock_sentiment("some example string")
    # TODO: Handle 'response' of type NewsStockSentiment
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNewsStockSentimentErrorBody
```

**Async**

```python
try:
    response = await async_client.news_stocks.get_news_stock_sentiment("some example string")
    # TODO: Handle 'response' of type NewsStockSentiment
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNewsStockSentimentErrorBody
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

**OnSuccess**: <code>[NewsStockSentiment](adanos_market_sentiment_api/models/news_stock_sentiment.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetNewsStockSentimentErrorBody](adanos_market_sentiment_api/errors/get_news_stock_sentiment_error.py)&#93;</code>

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
<summary><code>def get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(ticker: str, *, from_: Date | None = None, to: Date | None = None, days: int | None = None, request_options: RequestOptionsOrDict | None = None) -> NewsStockSentiment</code></summary>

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
try:
    response = client.news_stocks.get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(
        "some example string"
    )
    # TODO: Handle 'response' of type NewsStockSentiment
except ApiError as e:
    # TODO: Handle 'e.error' of type GetNewsStockSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
    ...
```

**Async**

```python
try:
    response = await async_client.news_stocks.get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api(
        "some example string"
    )
    # TODO: Handle 'response' of type NewsStockSentiment
except ApiError as e:
    # TODO: Handle 'e.error' of type GetNewsStockSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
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

**OnSuccess**: <code>[NewsStockSentiment](adanos_market_sentiment_api/models/news_stock_sentiment.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetNewsStockSentimentAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/get_news_stock_sentiment_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)&#93;</code>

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
<summary><code>def get_news_trending_countries(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, source: str | None = None, request_options: RequestOptionsOrDict | None = None) -> list[NewsTrendingCountry]</code></summary>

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
try:
    response = client.news_stocks.get_news_trending_countries()
    # TODO: Handle 'response' of type list[NewsTrendingCountry]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNewsTrendingCountriesErrorBody
```

**Async**

```python
try:
    response = await async_client.news_stocks.get_news_trending_countries()
    # TODO: Handle 'response' of type list[NewsTrendingCountry]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNewsTrendingCountriesErrorBody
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

**OnSuccess**: <code>list&#91;[NewsTrendingCountry](adanos_market_sentiment_api/models/news_trending_country.py)&#93;</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetNewsTrendingCountriesErrorBody](adanos_market_sentiment_api/errors/get_news_trending_countries_error.py)&#93;</code>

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
<summary><code>def get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api(*, from_: Date | None = None, to: Date | None = None, days: int | None = None, limit: int | None = 20, offset: int | None = 0, source: str | None = None, request_options: RequestOptionsOrDict | None = None) -> list[NewsTrendingCountry]</code></summary>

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
try:
    response = client.news_stocks.get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api()
    # TODO: Handle 'response' of type list[NewsTrendingCountry]
except ApiError as e:
    # TODO: Handle 'e.error' of type GetNewsTrendingCountriesAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
    ...
```

**Async**

```python
try:
    response = await async_client.news_stocks.get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api()
    # TODO: Handle 'response' of type list[NewsTrendingCountry]
except ApiError as e:
    # TODO: Handle 'e.error' of type GetNewsTrendingCountriesAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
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

**OnSuccess**: <code>list&#91;[NewsTrendingCountry](adanos_market_sentiment_api/models/news_trending_country.py)&#93;</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetNewsTrendingCountriesAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/get_news_trending_countries_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)&#93;</code>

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
<summary><code>def get_news_trending_sectors(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, source: str | None = None, request_options: RequestOptionsOrDict | None = None) -> list[NewsTrendingSector]</code></summary>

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
try:
    response = client.news_stocks.get_news_trending_sectors()
    # TODO: Handle 'response' of type list[NewsTrendingSector]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNewsTrendingSectorsErrorBody
```

**Async**

```python
try:
    response = await async_client.news_stocks.get_news_trending_sectors()
    # TODO: Handle 'response' of type list[NewsTrendingSector]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNewsTrendingSectorsErrorBody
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

**OnSuccess**: <code>list&#91;[NewsTrendingSector](adanos_market_sentiment_api/models/news_trending_sector.py)&#93;</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetNewsTrendingSectorsErrorBody](adanos_market_sentiment_api/errors/get_news_trending_sectors_error.py)&#93;</code>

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
<summary><code>def get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api(*, from_: Date | None = None, to: Date | None = None, days: int | None = None, limit: int | None = 20, offset: int | None = 0, source: str | None = None, request_options: RequestOptionsOrDict | None = None) -> list[NewsTrendingSector]</code></summary>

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
try:
    response = client.news_stocks.get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api()
    # TODO: Handle 'response' of type list[NewsTrendingSector]
except ApiError as e:
    # TODO: Handle 'e.error' of type GetNewsTrendingSectorsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
    ...
```

**Async**

```python
try:
    response = await async_client.news_stocks.get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api()
    # TODO: Handle 'response' of type list[NewsTrendingSector]
except ApiError as e:
    # TODO: Handle 'e.error' of type GetNewsTrendingSectorsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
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

**OnSuccess**: <code>list&#91;[NewsTrendingSector](adanos_market_sentiment_api/models/news_trending_sector.py)&#93;</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetNewsTrendingSectorsAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/get_news_trending_sectors_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)&#93;</code>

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
<summary><code>def get_news_trending_stocks(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, type_: TypeOrStr | None = None, source: str | None = None, request_options: RequestOptionsOrDict | None = None) -> list[NewsTrendingStock]</code></summary>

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
try:
    response = client.news_stocks.get_news_trending_stocks()
    # TODO: Handle 'response' of type list[NewsTrendingStock]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNewsTrendingStocksErrorBody
```

**Async**

```python
try:
    response = await async_client.news_stocks.get_news_trending_stocks()
    # TODO: Handle 'response' of type list[NewsTrendingStock]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNewsTrendingStocksErrorBody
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

**OnSuccess**: <code>list&#91;[NewsTrendingStock](adanos_market_sentiment_api/models/news_trending_stock.py)&#93;</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetNewsTrendingStocksErrorBody](adanos_market_sentiment_api/errors/get_news_trending_stocks_error.py)&#93;</code>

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
<summary><code>def get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api(*, from_: Date | None = None, to: Date | None = None, days: int | None = None, limit: int | None = 20, offset: int | None = 0, type_: TypeGetNewsTrendingStocksOrStr | None = None, source: str | None = None, request_options: RequestOptionsOrDict | None = None) -> list[NewsTrendingStock]</code></summary>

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
try:
    response = client.news_stocks.get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api()
    # TODO: Handle 'response' of type list[NewsTrendingStock]
except ApiError as e:
    # TODO: Handle 'e.error' of type GetNewsTrendingStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
    ...
```

**Async**

```python
try:
    response = await async_client.news_stocks.get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api()
    # TODO: Handle 'response' of type list[NewsTrendingStock]
except ApiError as e:
    # TODO: Handle 'e.error' of type GetNewsTrendingStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody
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

**OnSuccess**: <code>list&#91;[NewsTrendingStock](adanos_market_sentiment_api/models/news_trending_stock.py)&#93;</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetNewsTrendingStocksAdanosMarketSentimentApiDocumentationNewsStocksApiErrorBody](adanos_market_sentiment_api/errors/get_news_trending_stocks_adanos_market_sentiment_api_documentation_news_stocks_api_error.py)&#93;</code>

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
<summary><code>def search_news_stocks(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> NewsSearchResponse</code></summary>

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
try:
    response = client.news_stocks.search_news_stocks("some example string", limit=20)
    # TODO: Handle 'response' of type NewsSearchResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchNewsStocksErrorBody
```

**Async**

```python
try:
    response = await async_client.news_stocks.search_news_stocks("some example string", limit=20)
    # TODO: Handle 'response' of type NewsSearchResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchNewsStocksErrorBody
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

**OnSuccess**: <code>[NewsSearchResponse](adanos_market_sentiment_api/models/news_search_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[SearchNewsStocksErrorBody](adanos_market_sentiment_api/errors/search_news_stocks_error.py)&#93;</code>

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
<summary><code>def search_news_stocks1(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> NewsSearchResponse</code></summary>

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
try:
    response = client.news_stocks.search_news_stocks1("some example string", limit=20)
    # TODO: Handle 'response' of type NewsSearchResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchNewsStocks1ErrorBody
```

**Async**

```python
try:
    response = await async_client.news_stocks.search_news_stocks1("some example string", limit=20)
    # TODO: Handle 'response' of type NewsSearchResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchNewsStocks1ErrorBody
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

**OnSuccess**: <code>[NewsSearchResponse](adanos_market_sentiment_api/models/news_search_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[SearchNewsStocks1ErrorBody](adanos_market_sentiment_api/errors/search_news_stocks1_error.py)&#93;</code>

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
<summary><code>def compare_polymarket_stocks(tickers: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> PolymarketCompareResponse</code></summary>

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
try:
    response = client.polymarket_stocks.compare_polymarket_stocks("TSLA,NVDA,SKHY")
    # TODO: Handle 'response' of type PolymarketCompareResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ComparePolymarketStocksErrorBody
```

**Async**

```python
try:
    response = await async_client.polymarket_stocks.compare_polymarket_stocks("TSLA,NVDA,SKHY")
    # TODO: Handle 'response' of type PolymarketCompareResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ComparePolymarketStocksErrorBody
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

**OnSuccess**: <code>[PolymarketCompareResponse](adanos_market_sentiment_api/models/polymarket_compare_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[ComparePolymarketStocksErrorBody](adanos_market_sentiment_api/errors/compare_polymarket_stocks_error.py)&#93;</code>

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
<summary><code>def get_polymarket_market_sentiment(*, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> PolymarketMarketSentimentResponse</code></summary>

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
try:
    response = client.polymarket_stocks.get_polymarket_market_sentiment()
    # TODO: Handle 'response' of type PolymarketMarketSentimentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPolymarketMarketSentimentErrorBody
```

**Async**

```python
try:
    response = await async_client.polymarket_stocks.get_polymarket_market_sentiment()
    # TODO: Handle 'response' of type PolymarketMarketSentimentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPolymarketMarketSentimentErrorBody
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

**OnSuccess**: <code>[PolymarketMarketSentimentResponse](adanos_market_sentiment_api/models/polymarket_market_sentiment_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetPolymarketMarketSentimentErrorBody](adanos_market_sentiment_api/errors/get_polymarket_market_sentiment_error.py)&#93;</code>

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
<summary><code>def get_polymarket_stats(*, request_options: RequestOptionsOrDict | None = None) -> PolymarketStatsResponse</code></summary>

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
try:
    response = client.polymarket_stocks.get_polymarket_stats()
    # TODO: Handle 'response' of type PolymarketStatsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPolymarketStatsErrorBody
```

**Async**

```python
try:
    response = await async_client.polymarket_stocks.get_polymarket_stats()
    # TODO: Handle 'response' of type PolymarketStatsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPolymarketStatsErrorBody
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

**OnSuccess**: <code>[PolymarketStatsResponse](adanos_market_sentiment_api/models/polymarket_stats_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetPolymarketStatsErrorBody](adanos_market_sentiment_api/errors/get_polymarket_stats_error.py)&#93;</code>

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
<summary><code>def get_polymarket_stock(ticker: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> PolymarketStockDetailResponse</code></summary>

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
try:
    response = client.polymarket_stocks.get_polymarket_stock("AAPL")
    # TODO: Handle 'response' of type PolymarketStockDetailResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPolymarketStockErrorBody
```

**Async**

```python
try:
    response = await async_client.polymarket_stocks.get_polymarket_stock("AAPL")
    # TODO: Handle 'response' of type PolymarketStockDetailResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPolymarketStockErrorBody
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

**OnSuccess**: <code>[PolymarketStockDetailResponse](adanos_market_sentiment_api/models/polymarket_stock_detail_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetPolymarketStockErrorBody](adanos_market_sentiment_api/errors/get_polymarket_stock_error.py)&#93;</code>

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
<summary><code>def get_polymarket_stock_raw_mentions(ticker: str, *, from_: Date | None = None, to: Date | None = None, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> PolymarketRawMentionsResponse</code></summary>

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
try:
    response = client.polymarket_stocks.get_polymarket_stock_raw_mentions("TSLA", limit=50, offset=0)
    # TODO: Handle 'response' of type PolymarketRawMentionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPolymarketStockRawMentionsErrorBody
```

**Async**

```python
try:
    response = await async_client.polymarket_stocks.get_polymarket_stock_raw_mentions("TSLA", limit=50, offset=0)
    # TODO: Handle 'response' of type PolymarketRawMentionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPolymarketStockRawMentionsErrorBody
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

**OnSuccess**: <code>[PolymarketRawMentionsResponse](adanos_market_sentiment_api/models/polymarket_raw_mentions_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetPolymarketStockRawMentionsErrorBody](adanos_market_sentiment_api/errors/get_polymarket_stock_raw_mentions_error.py)&#93;</code>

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
<summary><code>def get_polymarket_trending_countries(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> list[PolymarketTrendingCountry]</code></summary>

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
try:
    response = client.polymarket_stocks.get_polymarket_trending_countries(limit=20, offset=0)
    # TODO: Handle 'response' of type list[PolymarketTrendingCountry]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPolymarketTrendingCountriesErrorBody
```

**Async**

```python
try:
    response = await async_client.polymarket_stocks.get_polymarket_trending_countries(limit=20, offset=0)
    # TODO: Handle 'response' of type list[PolymarketTrendingCountry]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPolymarketTrendingCountriesErrorBody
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

**OnSuccess**: <code>list&#91;[PolymarketTrendingCountry](adanos_market_sentiment_api/models/polymarket_trending_country.py)&#93;</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetPolymarketTrendingCountriesErrorBody](adanos_market_sentiment_api/errors/get_polymarket_trending_countries_error.py)&#93;</code>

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
<summary><code>def get_polymarket_trending_sectors(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> list[PolymarketTrendingSector]</code></summary>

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
try:
    response = client.polymarket_stocks.get_polymarket_trending_sectors(limit=20, offset=0)
    # TODO: Handle 'response' of type list[PolymarketTrendingSector]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPolymarketTrendingSectorsErrorBody
```

**Async**

```python
try:
    response = await async_client.polymarket_stocks.get_polymarket_trending_sectors(limit=20, offset=0)
    # TODO: Handle 'response' of type list[PolymarketTrendingSector]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPolymarketTrendingSectorsErrorBody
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

**OnSuccess**: <code>list&#91;[PolymarketTrendingSector](adanos_market_sentiment_api/models/polymarket_trending_sector.py)&#93;</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetPolymarketTrendingSectorsErrorBody](adanos_market_sentiment_api/errors/get_polymarket_trending_sectors_error.py)&#93;</code>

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
<summary><code>def get_polymarket_trending_stocks(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, type_: TypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> list[PolymarketTrendingStock]</code></summary>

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
try:
    response = client.polymarket_stocks.get_polymarket_trending_stocks(limit=20, offset=0, type_=Type.STOCK)
    # TODO: Handle 'response' of type list[PolymarketTrendingStock]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPolymarketTrendingStocksErrorBody
```

**Async**

```python
try:
    response = await async_client.polymarket_stocks.get_polymarket_trending_stocks(limit=20, offset=0, type_=Type.STOCK)
    # TODO: Handle 'response' of type list[PolymarketTrendingStock]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPolymarketTrendingStocksErrorBody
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

**OnSuccess**: <code>list&#91;[PolymarketTrendingStock](adanos_market_sentiment_api/models/polymarket_trending_stock.py)&#93;</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetPolymarketTrendingStocksErrorBody](adanos_market_sentiment_api/errors/get_polymarket_trending_stocks_error.py)&#93;</code>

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
<summary><code>def search_polymarket_stocks(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> PolymarketSearchResponse</code></summary>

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
try:
    response = client.polymarket_stocks.search_polymarket_stocks("tesla", limit=20)
    # TODO: Handle 'response' of type PolymarketSearchResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchPolymarketStocksErrorBody
```

**Async**

```python
try:
    response = await async_client.polymarket_stocks.search_polymarket_stocks("tesla", limit=20)
    # TODO: Handle 'response' of type PolymarketSearchResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchPolymarketStocksErrorBody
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

**OnSuccess**: <code>[PolymarketSearchResponse](adanos_market_sentiment_api/models/polymarket_search_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[SearchPolymarketStocksErrorBody](adanos_market_sentiment_api/errors/search_polymarket_stocks_error.py)&#93;</code>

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
<summary><code>def compare_reddit_crypto_tokens(symbols: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> CryptoCompareResponse</code></summary>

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
try:
    response = client.reddit_crypto.compare_reddit_crypto_tokens("some example string")
    # TODO: Handle 'response' of type CryptoCompareResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CompareRedditCryptoTokensErrorBody
```

**Async**

```python
try:
    response = await async_client.reddit_crypto.compare_reddit_crypto_tokens("some example string")
    # TODO: Handle 'response' of type CryptoCompareResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CompareRedditCryptoTokensErrorBody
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

**OnSuccess**: <code>[CryptoCompareResponse](adanos_market_sentiment_api/models/crypto_compare_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[CompareRedditCryptoTokensErrorBody](adanos_market_sentiment_api/errors/compare_reddit_crypto_tokens_error.py)&#93;</code>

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
<summary><code>def compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api(symbols: str, *, from_: Date | None = None, to: Date | None = None, days: int | None = None, request_options: RequestOptionsOrDict | None = None) -> CryptoCompareResponse</code></summary>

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
try:
    response = client.reddit_crypto.compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        "some example string"
    )
    # TODO: Handle 'response' of type CryptoCompareResponse
except ApiError as e:
    # TODO: Handle 'e.error' of type
    # CompareRedditCryptoTokensAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
    ...
```

**Async**

```python
try:
    response = await async_client.reddit_crypto.compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        "some example string"
    )
    # TODO: Handle 'response' of type CryptoCompareResponse
except ApiError as e:
    # TODO: Handle 'e.error' of type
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

**OnSuccess**: <code>[CryptoCompareResponse](adanos_market_sentiment_api/models/crypto_compare_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[CompareRedditCryptoTokensAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody](adanos_market_sentiment_api/errors/compare_reddit_crypto_tokens_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py)&#93;</code>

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
<summary><code>def get_reddit_crypto_market_sentiment(*, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> CryptoMarketSentimentResponse</code></summary>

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
try:
    response = client.reddit_crypto.get_reddit_crypto_market_sentiment()
    # TODO: Handle 'response' of type CryptoMarketSentimentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRedditCryptoMarketSentimentErrorBody
```

**Async**

```python
try:
    response = await async_client.reddit_crypto.get_reddit_crypto_market_sentiment()
    # TODO: Handle 'response' of type CryptoMarketSentimentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRedditCryptoMarketSentimentErrorBody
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

**OnSuccess**: <code>[CryptoMarketSentimentResponse](adanos_market_sentiment_api/models/crypto_market_sentiment_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetRedditCryptoMarketSentimentErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_market_sentiment_error.py)&#93;</code>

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
<summary><code>def get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api(*, from_: Date | None = None, to: Date | None = None, days: int | None = None, request_options: RequestOptionsOrDict | None = None) -> CryptoMarketSentimentResponse</code></summary>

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
try:
    response = client.reddit_crypto.get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api()
    # TODO: Handle 'response' of type CryptoMarketSentimentResponse
except ApiError as e:
    # TODO: Handle 'e.error' of type
    # GetRedditCryptoMarketSentimentAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
    ...
```

**Async**

```python
try:
    response = await async_client.reddit_crypto.get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api()
    # TODO: Handle 'response' of type CryptoMarketSentimentResponse
except ApiError as e:
    # TODO: Handle 'e.error' of type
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

**OnSuccess**: <code>[CryptoMarketSentimentResponse](adanos_market_sentiment_api/models/crypto_market_sentiment_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetRedditCryptoMarketSentimentAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_market_sentiment_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py)&#93;</code>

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
<summary><code>def get_reddit_crypto_stats(*, request_options: RequestOptionsOrDict | None = None) -> CryptoStatsResponse</code></summary>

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
try:
    response = client.reddit_crypto.get_reddit_crypto_stats()
    # TODO: Handle 'response' of type CryptoStatsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRedditCryptoStatsErrorBody
```

**Async**

```python
try:
    response = await async_client.reddit_crypto.get_reddit_crypto_stats()
    # TODO: Handle 'response' of type CryptoStatsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRedditCryptoStatsErrorBody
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

**OnSuccess**: <code>[CryptoStatsResponse](adanos_market_sentiment_api/models/crypto_stats_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetRedditCryptoStatsErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_stats_error.py)&#93;</code>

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
<summary><code>def get_reddit_crypto_token(symbol: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> CryptoTokenSentiment</code></summary>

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
try:
    response = client.reddit_crypto.get_reddit_crypto_token("some example string")
    # TODO: Handle 'response' of type CryptoTokenSentiment
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRedditCryptoTokenErrorBody
```

**Async**

```python
try:
    response = await async_client.reddit_crypto.get_reddit_crypto_token("some example string")
    # TODO: Handle 'response' of type CryptoTokenSentiment
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRedditCryptoTokenErrorBody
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

**OnSuccess**: <code>[CryptoTokenSentiment](adanos_market_sentiment_api/models/crypto_token_sentiment.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetRedditCryptoTokenErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_token_error.py)&#93;</code>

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
<summary><code>def get_reddit_crypto_token_mentions(symbol: str, *, from_: Date | None = None, to: Date | None = None, limit: int | None = 50, offset: int | None = 0, include_inherited: bool | None = False, request_options: RequestOptionsOrDict | None = None) -> CryptoRawMentionsResponse</code></summary>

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
try:
    response = client.reddit_crypto.get_reddit_crypto_token_mentions("some example string")
    # TODO: Handle 'response' of type CryptoRawMentionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRedditCryptoTokenMentionsErrorBody
```

**Async**

```python
try:
    response = await async_client.reddit_crypto.get_reddit_crypto_token_mentions("some example string")
    # TODO: Handle 'response' of type CryptoRawMentionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRedditCryptoTokenMentionsErrorBody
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

**OnSuccess**: <code>[CryptoRawMentionsResponse](adanos_market_sentiment_api/models/crypto_raw_mentions_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetRedditCryptoTokenMentionsErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_token_mentions_error.py)&#93;</code>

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
<summary><code>def get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api(symbol: str, *, from_: Date | None = None, to: Date | None = None, days: int | None = None, limit: int | None = 50, offset: int | None = 0, include_inherited: bool | None = False, request_options: RequestOptionsOrDict | None = None) -> CryptoRawMentionsResponse</code></summary>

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
try:
    response = client.reddit_crypto.get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        "some example string"
    )
    # TODO: Handle 'response' of type CryptoRawMentionsResponse
except ApiError as e:
    # TODO: Handle 'e.error' of type
    # GetRedditCryptoTokenMentionsAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
    ...
```

**Async**

```python
try:
    response = await async_client.reddit_crypto.get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        "some example string"
    )
    # TODO: Handle 'response' of type CryptoRawMentionsResponse
except ApiError as e:
    # TODO: Handle 'e.error' of type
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

**OnSuccess**: <code>[CryptoRawMentionsResponse](adanos_market_sentiment_api/models/crypto_raw_mentions_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetRedditCryptoTokenMentionsAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_token_mentions_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py)&#93;</code>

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
<summary><code>def get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api(symbol: str, *, from_: Date | None = None, to: Date | None = None, days: int | None = None, request_options: RequestOptionsOrDict | None = None) -> CryptoTokenSentiment</code></summary>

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
try:
    response = client.reddit_crypto.get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        "some example string"
    )
    # TODO: Handle 'response' of type CryptoTokenSentiment
except ApiError as e:
    # TODO: Handle 'e.error' of type GetRedditCryptoTokenAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
    ...
```

**Async**

```python
try:
    response = await async_client.reddit_crypto.get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api(
        "some example string"
    )
    # TODO: Handle 'response' of type CryptoTokenSentiment
except ApiError as e:
    # TODO: Handle 'e.error' of type GetRedditCryptoTokenAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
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

**OnSuccess**: <code>[CryptoTokenSentiment](adanos_market_sentiment_api/models/crypto_token_sentiment.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetRedditCryptoTokenAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_token_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py)&#93;</code>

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
<summary><code>def get_reddit_crypto_trending(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> list[CryptoTrendingToken]</code></summary>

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
try:
    response = client.reddit_crypto.get_reddit_crypto_trending()
    # TODO: Handle 'response' of type list[CryptoTrendingToken]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRedditCryptoTrendingErrorBody
```

**Async**

```python
try:
    response = await async_client.reddit_crypto.get_reddit_crypto_trending()
    # TODO: Handle 'response' of type list[CryptoTrendingToken]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRedditCryptoTrendingErrorBody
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

**OnSuccess**: <code>list&#91;[CryptoTrendingToken](adanos_market_sentiment_api/models/crypto_trending_token.py)&#93;</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetRedditCryptoTrendingErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_trending_error.py)&#93;</code>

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
<summary><code>def get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api(*, from_: Date | None = None, to: Date | None = None, days: int | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> list[CryptoTrendingToken]</code></summary>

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
try:
    response = client.reddit_crypto.get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api()
    # TODO: Handle 'response' of type list[CryptoTrendingToken]
except ApiError as e:
    # TODO: Handle 'e.error' of type
    # GetRedditCryptoTrendingAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody
    ...
```

**Async**

```python
try:
    response = await async_client.reddit_crypto.get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api()
    # TODO: Handle 'response' of type list[CryptoTrendingToken]
except ApiError as e:
    # TODO: Handle 'e.error' of type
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

**OnSuccess**: <code>list&#91;[CryptoTrendingToken](adanos_market_sentiment_api/models/crypto_trending_token.py)&#93;</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetRedditCryptoTrendingAdanosMarketSentimentApiDocumentationRedditCryptoApiErrorBody](adanos_market_sentiment_api/errors/get_reddit_crypto_trending_adanos_market_sentiment_api_documentation_reddit_crypto_api_error.py)&#93;</code>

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
<summary><code>def search_reddit_crypto(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> CryptoSearchResponse</code></summary>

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
try:
    response = client.reddit_crypto.search_reddit_crypto("some example string", limit=20)
    # TODO: Handle 'response' of type CryptoSearchResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchRedditCryptoErrorBody
```

**Async**

```python
try:
    response = await async_client.reddit_crypto.search_reddit_crypto("some example string", limit=20)
    # TODO: Handle 'response' of type CryptoSearchResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchRedditCryptoErrorBody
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

**OnSuccess**: <code>[CryptoSearchResponse](adanos_market_sentiment_api/models/crypto_search_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[SearchRedditCryptoErrorBody](adanos_market_sentiment_api/errors/search_reddit_crypto_error.py)&#93;</code>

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
<summary><code>def search_reddit_crypto1(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> CryptoSearchResponse</code></summary>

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
try:
    response = client.reddit_crypto.search_reddit_crypto1("some example string", limit=20)
    # TODO: Handle 'response' of type CryptoSearchResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchRedditCrypto1ErrorBody
```

**Async**

```python
try:
    response = await async_client.reddit_crypto.search_reddit_crypto1("some example string", limit=20)
    # TODO: Handle 'response' of type CryptoSearchResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchRedditCrypto1ErrorBody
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

**OnSuccess**: <code>[CryptoSearchResponse](adanos_market_sentiment_api/models/crypto_search_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[SearchRedditCrypto1ErrorBody](adanos_market_sentiment_api/errors/search_reddit_crypto1_error.py)&#93;</code>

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
<summary><code>def compare_stocks(tickers: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> CompareResponse</code></summary>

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
try:
    response = client.reddit_stocks.compare_stocks("TSLA,NVDA,AMD")
    # TODO: Handle 'response' of type CompareResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CompareStocksErrorBody
```

**Async**

```python
try:
    response = await async_client.reddit_stocks.compare_stocks("TSLA,NVDA,AMD")
    # TODO: Handle 'response' of type CompareResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CompareStocksErrorBody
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

**OnSuccess**: <code>[CompareResponse](adanos_market_sentiment_api/models/compare_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[CompareStocksErrorBody](adanos_market_sentiment_api/errors/compare_stocks_error.py)&#93;</code>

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
<summary><code>def get_reddit_market_sentiment(*, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> RedditMarketSentimentResponse</code></summary>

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
try:
    response = client.reddit_stocks.get_reddit_market_sentiment()
    # TODO: Handle 'response' of type RedditMarketSentimentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRedditMarketSentimentErrorBody
```

**Async**

```python
try:
    response = await async_client.reddit_stocks.get_reddit_market_sentiment()
    # TODO: Handle 'response' of type RedditMarketSentimentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRedditMarketSentimentErrorBody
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

**OnSuccess**: <code>[RedditMarketSentimentResponse](adanos_market_sentiment_api/models/reddit_market_sentiment_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetRedditMarketSentimentErrorBody](adanos_market_sentiment_api/errors/get_reddit_market_sentiment_error.py)&#93;</code>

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
<summary><code>def get_stats(*, request_options: RequestOptionsOrDict | None = None) -> RedditStatsResponse</code></summary>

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
try:
    response = client.reddit_stocks.get_stats()
    # TODO: Handle 'response' of type RedditStatsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStatsErrorBody
```

**Async**

```python
try:
    response = await async_client.reddit_stocks.get_stats()
    # TODO: Handle 'response' of type RedditStatsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStatsErrorBody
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

**OnSuccess**: <code>[RedditStatsResponse](adanos_market_sentiment_api/models/reddit_stats_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetStatsErrorBody](adanos_market_sentiment_api/errors/get_stats_error.py)&#93;</code>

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
<summary><code>def get_stock_explanation(ticker: str, *, request_options: RequestOptionsOrDict | None = None) -> StockExplanationResponse</code></summary>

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
try:
    response = client.reddit_stocks.get_stock_explanation("some example string")
    # TODO: Handle 'response' of type StockExplanationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStockExplanationErrorBody
```

**Async**

```python
try:
    response = await async_client.reddit_stocks.get_stock_explanation("some example string")
    # TODO: Handle 'response' of type StockExplanationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStockExplanationErrorBody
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

**OnSuccess**: <code>[StockExplanationResponse](adanos_market_sentiment_api/models/stock_explanation_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetStockExplanationErrorBody](adanos_market_sentiment_api/errors/get_stock_explanation_error.py)&#93;</code>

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
<summary><code>def get_stock_raw_mentions(ticker: str, *, from_: Date | None = None, to: Date | None = None, limit: int | None = 50, offset: int | None = 0, include_inherited: bool | None = False, request_options: RequestOptionsOrDict | None = None) -> RedditRawMentionsResponse</code></summary>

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
try:
    response = client.reddit_stocks.get_stock_raw_mentions("some example string", limit=50, offset=0)
    # TODO: Handle 'response' of type RedditRawMentionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStockRawMentionsErrorBody
```

**Async**

```python
try:
    response = await async_client.reddit_stocks.get_stock_raw_mentions("some example string", limit=50, offset=0)
    # TODO: Handle 'response' of type RedditRawMentionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStockRawMentionsErrorBody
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

**OnSuccess**: <code>[RedditRawMentionsResponse](adanos_market_sentiment_api/models/reddit_raw_mentions_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetStockRawMentionsErrorBody](adanos_market_sentiment_api/errors/get_stock_raw_mentions_error.py)&#93;</code>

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
<summary><code>def get_stock_sentiment(ticker: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> StockSentiment</code></summary>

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
try:
    response = client.reddit_stocks.get_stock_sentiment("some example string")
    # TODO: Handle 'response' of type StockSentiment
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStockSentimentErrorBody
```

**Async**

```python
try:
    response = await async_client.reddit_stocks.get_stock_sentiment("some example string")
    # TODO: Handle 'response' of type StockSentiment
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStockSentimentErrorBody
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

**OnSuccess**: <code>[StockSentiment](adanos_market_sentiment_api/models/stock_sentiment.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetStockSentimentErrorBody](adanos_market_sentiment_api/errors/get_stock_sentiment_error.py)&#93;</code>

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
<summary><code>def get_trending_countries(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> list[TrendingCountry]</code></summary>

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
try:
    response = client.reddit_stocks.get_trending_countries(limit=10, offset=0)
    # TODO: Handle 'response' of type list[TrendingCountry]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTrendingCountriesErrorBody
```

**Async**

```python
try:
    response = await async_client.reddit_stocks.get_trending_countries(limit=10, offset=0)
    # TODO: Handle 'response' of type list[TrendingCountry]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTrendingCountriesErrorBody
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

**OnSuccess**: <code>list&#91;[TrendingCountry](adanos_market_sentiment_api/models/trending_country.py)&#93;</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetTrendingCountriesErrorBody](adanos_market_sentiment_api/errors/get_trending_countries_error.py)&#93;</code>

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
<summary><code>def get_trending_sectors(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> list[TrendingSector]</code></summary>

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
try:
    response = client.reddit_stocks.get_trending_sectors(limit=10, offset=0)
    # TODO: Handle 'response' of type list[TrendingSector]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTrendingSectorsErrorBody
```

**Async**

```python
try:
    response = await async_client.reddit_stocks.get_trending_sectors(limit=10, offset=0)
    # TODO: Handle 'response' of type list[TrendingSector]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTrendingSectorsErrorBody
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

**OnSuccess**: <code>list&#91;[TrendingSector](adanos_market_sentiment_api/models/trending_sector.py)&#93;</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetTrendingSectorsErrorBody](adanos_market_sentiment_api/errors/get_trending_sectors_error.py)&#93;</code>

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
<summary><code>def get_trending_stocks(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, type_: TypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> list[TrendingStock]</code></summary>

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
try:
    response = client.reddit_stocks.get_trending_stocks(limit=10, offset=0, type_=Type.STOCK)
    # TODO: Handle 'response' of type list[TrendingStock]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTrendingStocksErrorBody
```

**Async**

```python
try:
    response = await async_client.reddit_stocks.get_trending_stocks(limit=10, offset=0, type_=Type.STOCK)
    # TODO: Handle 'response' of type list[TrendingStock]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTrendingStocksErrorBody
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

**OnSuccess**: <code>list&#91;[TrendingStock](adanos_market_sentiment_api/models/trending_stock.py)&#93;</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetTrendingStocksErrorBody](adanos_market_sentiment_api/errors/get_trending_stocks_error.py)&#93;</code>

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
<summary><code>def search_stocks(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> SearchResponse</code></summary>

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
try:
    response = client.reddit_stocks.search_stocks("tesla", limit=20)
    # TODO: Handle 'response' of type SearchResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchStocksErrorBody
```

**Async**

```python
try:
    response = await async_client.reddit_stocks.search_stocks("tesla", limit=20)
    # TODO: Handle 'response' of type SearchResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchStocksErrorBody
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

**OnSuccess**: <code>[SearchResponse](adanos_market_sentiment_api/models/search_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[SearchStocksErrorBody](adanos_market_sentiment_api/errors/search_stocks_error.py)&#93;</code>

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
<summary><code>def compare_x_stocks(tickers: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> XCompareResponse</code></summary>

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
try:
    response = client.x_twitter_stocks.compare_x_stocks("TSLA,NVDA,AMD")
    # TODO: Handle 'response' of type XCompareResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CompareXStocksErrorBody
```

**Async**

```python
try:
    response = await async_client.x_twitter_stocks.compare_x_stocks("TSLA,NVDA,AMD")
    # TODO: Handle 'response' of type XCompareResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CompareXStocksErrorBody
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

**OnSuccess**: <code>[XCompareResponse](adanos_market_sentiment_api/models/x_compare_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[CompareXStocksErrorBody](adanos_market_sentiment_api/errors/compare_x_stocks_error.py)&#93;</code>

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
<summary><code>def get_x_market_sentiment(*, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> XMarketSentimentResponse</code></summary>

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
try:
    response = client.x_twitter_stocks.get_x_market_sentiment()
    # TODO: Handle 'response' of type XMarketSentimentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetXMarketSentimentErrorBody
```

**Async**

```python
try:
    response = await async_client.x_twitter_stocks.get_x_market_sentiment()
    # TODO: Handle 'response' of type XMarketSentimentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetXMarketSentimentErrorBody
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

**OnSuccess**: <code>[XMarketSentimentResponse](adanos_market_sentiment_api/models/x_market_sentiment_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetXMarketSentimentErrorBody](adanos_market_sentiment_api/errors/get_x_market_sentiment_error.py)&#93;</code>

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
<summary><code>def get_x_stats(*, request_options: RequestOptionsOrDict | None = None) -> XStatsResponse</code></summary>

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
try:
    response = client.x_twitter_stocks.get_x_stats()
    # TODO: Handle 'response' of type XStatsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetXStatsErrorBody
```

**Async**

```python
try:
    response = await async_client.x_twitter_stocks.get_x_stats()
    # TODO: Handle 'response' of type XStatsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetXStatsErrorBody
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

**OnSuccess**: <code>[XStatsResponse](adanos_market_sentiment_api/models/x_stats_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetXStatsErrorBody](adanos_market_sentiment_api/errors/get_x_stats_error.py)&#93;</code>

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
<summary><code>def get_x_stock_explanation(ticker: str, *, request_options: RequestOptionsOrDict | None = None) -> StockExplanationResponse</code></summary>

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
try:
    response = client.x_twitter_stocks.get_x_stock_explanation("some example string")
    # TODO: Handle 'response' of type StockExplanationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetXStockExplanationErrorBody
```

**Async**

```python
try:
    response = await async_client.x_twitter_stocks.get_x_stock_explanation("some example string")
    # TODO: Handle 'response' of type StockExplanationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetXStockExplanationErrorBody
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

**OnSuccess**: <code>[StockExplanationResponse](adanos_market_sentiment_api/models/stock_explanation_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetXStockExplanationErrorBody](adanos_market_sentiment_api/errors/get_x_stock_explanation_error.py)&#93;</code>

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
<summary><code>def get_x_stock_raw_mentions(ticker: str, *, from_: Date | None = None, to: Date | None = None, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> XRawMentionsResponse</code></summary>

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
try:
    response = client.x_twitter_stocks.get_x_stock_raw_mentions("TSLA", limit=50, offset=0)
    # TODO: Handle 'response' of type XRawMentionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetXStockRawMentionsErrorBody
```

**Async**

```python
try:
    response = await async_client.x_twitter_stocks.get_x_stock_raw_mentions("TSLA", limit=50, offset=0)
    # TODO: Handle 'response' of type XRawMentionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetXStockRawMentionsErrorBody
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

**OnSuccess**: <code>[XRawMentionsResponse](adanos_market_sentiment_api/models/x_raw_mentions_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetXStockRawMentionsErrorBody](adanos_market_sentiment_api/errors/get_x_stock_raw_mentions_error.py)&#93;</code>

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
<summary><code>def get_x_stock_sentiment(ticker: str, *, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> XStockDetailResponse</code></summary>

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
try:
    response = client.x_twitter_stocks.get_x_stock_sentiment("TSLA")
    # TODO: Handle 'response' of type XStockDetailResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetXStockSentimentErrorBody
```

**Async**

```python
try:
    response = await async_client.x_twitter_stocks.get_x_stock_sentiment("TSLA")
    # TODO: Handle 'response' of type XStockDetailResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetXStockSentimentErrorBody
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

**OnSuccess**: <code>[XStockDetailResponse](adanos_market_sentiment_api/models/x_stock_detail_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetXStockSentimentErrorBody](adanos_market_sentiment_api/errors/get_x_stock_sentiment_error.py)&#93;</code>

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
<summary><code>def get_x_trending_countries(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> list[XTrendingCountry]</code></summary>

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
try:
    response = client.x_twitter_stocks.get_x_trending_countries(limit=10, offset=0)
    # TODO: Handle 'response' of type list[XTrendingCountry]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetXTrendingCountriesErrorBody
```

**Async**

```python
try:
    response = await async_client.x_twitter_stocks.get_x_trending_countries(limit=10, offset=0)
    # TODO: Handle 'response' of type list[XTrendingCountry]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetXTrendingCountriesErrorBody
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

**OnSuccess**: <code>list&#91;[XTrendingCountry](adanos_market_sentiment_api/models/x_trending_country.py)&#93;</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetXTrendingCountriesErrorBody](adanos_market_sentiment_api/errors/get_x_trending_countries_error.py)&#93;</code>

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
<summary><code>def get_x_trending_sectors(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> list[XTrendingSector]</code></summary>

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
try:
    response = client.x_twitter_stocks.get_x_trending_sectors(limit=10, offset=0)
    # TODO: Handle 'response' of type list[XTrendingSector]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetXTrendingSectorsErrorBody
```

**Async**

```python
try:
    response = await async_client.x_twitter_stocks.get_x_trending_sectors(limit=10, offset=0)
    # TODO: Handle 'response' of type list[XTrendingSector]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetXTrendingSectorsErrorBody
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

**OnSuccess**: <code>list&#91;[XTrendingSector](adanos_market_sentiment_api/models/x_trending_sector.py)&#93;</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetXTrendingSectorsErrorBody](adanos_market_sentiment_api/errors/get_x_trending_sectors_error.py)&#93;</code>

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
<summary><code>def get_x_trending_stocks(*, from_: Date | None = None, to: Date | None = None, limit: int | None = 20, offset: int | None = 0, type_: TypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> list[XTrendingStock]</code></summary>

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
try:
    response = client.x_twitter_stocks.get_x_trending_stocks(limit=20, offset=0, type_=Type.STOCK)
    # TODO: Handle 'response' of type list[XTrendingStock]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetXTrendingStocksErrorBody
```

**Async**

```python
try:
    response = await async_client.x_twitter_stocks.get_x_trending_stocks(limit=20, offset=0, type_=Type.STOCK)
    # TODO: Handle 'response' of type list[XTrendingStock]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetXTrendingStocksErrorBody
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

**OnSuccess**: <code>list&#91;[XTrendingStock](adanos_market_sentiment_api/models/x_trending_stock.py)&#93;</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[GetXTrendingStocksErrorBody](adanos_market_sentiment_api/errors/get_x_trending_stocks_error.py)&#93;</code>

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
<summary><code>def search_x_stocks(q: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> XSearchResponse</code></summary>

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
try:
    response = client.x_twitter_stocks.search_x_stocks("tesla", limit=20)
    # TODO: Handle 'response' of type XSearchResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchXStocksErrorBody
```

**Async**

```python
try:
    response = await async_client.x_twitter_stocks.search_x_stocks("tesla", limit=20)
    # TODO: Handle 'response' of type XSearchResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchXStocksErrorBody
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

**OnSuccess**: <code>[XSearchResponse](adanos_market_sentiment_api/models/x_search_response.py)</code> -- Successful Response

**OnError**: <code>[ApiError](adanos_market_sentiment_api/core/exceptions.py)&#91;[SearchXStocksErrorBody](adanos_market_sentiment_api/errors/search_x_stocks_error.py)&#93;</code>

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

