from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.analyze_sentiment_text1_error import AnalyzeSentimentText1ErrorBody, analyze_sentiment_text1_error_mapper
from ..errors.analyze_sentiment_text_error import AnalyzeSentimentTextErrorBody, analyze_sentiment_text_error_mapper
from ..models.sentiment_analyze_request import SentimentAnalyzeRequest, SentimentAnalyzeRequestDict
from ..models.sentiment_analyze_response import SentimentAnalyzeResponse
from ..server.server import Server


class FinanceSentiment:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FinanceSentimentWithRawResponse(client, server, auth)

    def analyze_sentiment_text(
        self,
        body: SentimentAnalyzeRequest | SentimentAnalyzeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SentimentAnalyzeResponse:
        """**Professional account required.** Free and Hobby accounts cannot use this endpoint.

        Analyze a single financial or trading text using the Adanos finance-tuned sentiment engine.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Rate limit exceeded Sentiment inference service unavailable Request body
                validation failed Professional account required ``error`` is ``ErrorResponse | Any | HttpValidationError
                | RateLimitError | RawError``."""
        return unwrap(self._with_raw_response.analyze_sentiment_text(body, request_options=request_options))

    def analyze_sentiment_text1(
        self,
        body: SentimentAnalyzeRequest | SentimentAnalyzeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SentimentAnalyzeResponse:
        """**Professional account required.** Free and Hobby accounts cannot use this endpoint.

        Returns the sentiment of one financial text, such as a news headline or a sentence about a company. Pass
        ``target`` (for example ``Apple`` or ``AAPL``) to get the sentiment for that company. Scored by Adanos News
        Sentiment 5.5, our own model built for financial news.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Rate limit exceeded Sentiment inference service unavailable Request body
                validation failed Professional account required ``error`` is ``ErrorResponse | Any | HttpValidationError
                | RateLimitError | RawError``."""
        return unwrap(self._with_raw_response.analyze_sentiment_text1(body, request_options=request_options))

    @property
    def with_raw_response(self) -> FinanceSentimentWithRawResponse:
        return self._with_raw_response


class AsyncFinanceSentiment:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFinanceSentimentWithRawResponse(client, server, auth)

    async def analyze_sentiment_text(
        self,
        body: SentimentAnalyzeRequest | SentimentAnalyzeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SentimentAnalyzeResponse:
        """**Professional account required.** Free and Hobby accounts cannot use this endpoint.

        Analyze a single financial or trading text using the Adanos finance-tuned sentiment engine.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Rate limit exceeded Sentiment inference service unavailable Request body
                validation failed Professional account required ``error`` is ``ErrorResponse | Any | HttpValidationError
                | RateLimitError | RawError``."""
        return unwrap(await self._with_raw_response.analyze_sentiment_text(body, request_options=request_options))

    async def analyze_sentiment_text1(
        self,
        body: SentimentAnalyzeRequest | SentimentAnalyzeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SentimentAnalyzeResponse:
        """**Professional account required.** Free and Hobby accounts cannot use this endpoint.

        Returns the sentiment of one financial text, such as a news headline or a sentence about a company. Pass
        ``target`` (for example ``Apple`` or ``AAPL``) to get the sentiment for that company. Scored by Adanos News
        Sentiment 5.5, our own model built for financial news.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful Response

        Raises:
            ApiError: Authentication failed Rate limit exceeded Sentiment inference service unavailable Request body
                validation failed Professional account required ``error`` is ``ErrorResponse | Any | HttpValidationError
                | RateLimitError | RawError``."""
        return unwrap(await self._with_raw_response.analyze_sentiment_text1(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncFinanceSentimentWithRawResponse:
        return self._with_raw_response


class FinanceSentimentWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def analyze_sentiment_text(
        self,
        body: SentimentAnalyzeRequest | SentimentAnalyzeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SentimentAnalyzeResponse, AnalyzeSentimentTextErrorBody]:
        """**Professional account required.** Free and Hobby accounts cannot use this endpoint.

        Analyze a single financial or trading text using the Adanos finance-tuned sentiment engine.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/analyze"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SentimentAnalyzeRequest | SentimentAnalyzeRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[SentimentAnalyzeResponse],
            error_mapper=analyze_sentiment_text_error_mapper,
            request_options=request_options,
        )

    def analyze_sentiment_text1(
        self,
        body: SentimentAnalyzeRequest | SentimentAnalyzeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SentimentAnalyzeResponse, AnalyzeSentimentText1ErrorBody]:
        """**Professional account required.** Free and Hobby accounts cannot use this endpoint.

        Returns the sentiment of one financial text, such as a news headline or a sentence about a company. Pass
        ``target`` (for example ``Apple`` or ``AAPL``) to get the sentiment for that company. Scored by Adanos News
        Sentiment 5.5, our own model built for financial news.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sentiment/v1/analyze"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SentimentAnalyzeRequest | SentimentAnalyzeRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[SentimentAnalyzeResponse],
            error_mapper=analyze_sentiment_text1_error_mapper,
            request_options=request_options,
        )


class AsyncFinanceSentimentWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def analyze_sentiment_text(
        self,
        body: SentimentAnalyzeRequest | SentimentAnalyzeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SentimentAnalyzeResponse, AnalyzeSentimentTextErrorBody]:
        """**Professional account required.** Free and Hobby accounts cannot use this endpoint.

        Analyze a single financial or trading text using the Adanos finance-tuned sentiment engine.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/analyze"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SentimentAnalyzeRequest | SentimentAnalyzeRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[SentimentAnalyzeResponse],
            error_mapper=analyze_sentiment_text_error_mapper,
            request_options=request_options,
        )

    async def analyze_sentiment_text1(
        self,
        body: SentimentAnalyzeRequest | SentimentAnalyzeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SentimentAnalyzeResponse, AnalyzeSentimentText1ErrorBody]:
        """**Professional account required.** Free and Hobby accounts cannot use this endpoint.

        Returns the sentiment of one financial text, such as a news headline or a sentence about a company. Pass
        ``target`` (for example ``Apple`` or ``AAPL``) to get the sentiment for that company. Scored by Adanos News
        Sentiment 5.5, our own model built for financial news.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sentiment/v1/analyze"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SentimentAnalyzeRequest | SentimentAnalyzeRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[SentimentAnalyzeResponse],
            error_mapper=analyze_sentiment_text1_error_mapper,
            request_options=request_options,
        )
