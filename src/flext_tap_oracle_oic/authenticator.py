"""Oracle OIC OAuth2 authenticator.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from time import monotonic
from typing import TYPE_CHECKING, ClassVar

from flext_api import FlextApi, FlextApiSettings

from flext_tap_oracle_oic import c, p, r, t, u

if TYPE_CHECKING:
    from flext_tap_oracle_oic import FlextTapOracleOicSettings


class FlextTapOracleOicAuthenticator:
    """Real Oracle OIC OAuth2 authenticator implementation."""

    logger: ClassVar[p.Logger] = u.fetch_logger(__name__)

    def __init__(
        self,
        settings: FlextTapOracleOicSettings,
        api_client: FlextApi | None = None,
    ) -> None:
        """Initialize the authenticator with OAuth2 configuration.

        Args:
            settings: Namespaced tap settings supplying the OAuth2 client
                credentials and token URL.
            api_client: HTTP client used for token requests; a default
                ``FlextApi`` is constructed when omitted.

        """
        # NOTE (multi-agent): settings live on self; methods read
        # self.settings.TapOracleOic.* (namespaced SSOT, ADR-005).
        self.settings = settings
        self._access_token: str | None = None
        self._expires_at = 0.0
        if api_client is None:
            api_config = FlextApiSettings.model_validate({})
            self._api_client: FlextApi = FlextApi(runtime_settings=api_config)
        else:
            self._api_client = api_client

    @property
    def access_token(self) -> str | None:
        """The stored OAuth2 access token, or ``None`` before the first fetch."""
        return self._access_token

    @property
    def api_client(self) -> FlextApi:
        """The HTTP client used for token requests."""
        return self._api_client

    def fetch_access_token(self) -> p.Result[str]:
        """Return the stored access token, or ask for one when it has expired.

        A response without a numeric ``expires_in`` gives a token for one use.

        Returns:
            Result succeeding with the access token (also stored on the
            authenticator), or failing with the request, HTTP-status,
            or response-payload error.

        """
        if self._access_token and monotonic() < self._expires_at:
            return r[str].ok(self._access_token)
        try:
            return self._token_response().flat_map(self._extract_access_token)
        except c.Meltano.SINGER_SAFE_EXCEPTIONS as e:
            return r[str].fail_op("OAuth2 authentication", e)

    def _token_response(self) -> p.Result[t.JsonMapping]:
        """Post the client-credentials request and return its JSON payload.

        Returns:
            Result succeeding with the token response mapping, or failing with
            the request, HTTP-status, or payload error.

        """
        token_request_data = "&".join(
            f"{key}={value}"
            for key, value in {
                "grant_type": "client_credentials",
                "client_id": self.settings.TapOracleOic.oauth_client_id,
                "client_secret": self.settings.TapOracleOic.oauth_client_secret,
                "audience": self.settings.TapOracleOic.oauth_audience,
            }.items()
            if value is not None
        )
        response_result = self._api_client.post(
            self.settings.TapOracleOic.oauth_token_url,
            data=token_request_data,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )
        if response_result.failure:
            return r[t.JsonMapping].fail_op("OAuth2 request", response_result.error)
        response = response_result.value
        if response.status_code >= c.TapOracleOic.HTTP_ERROR_STATUS_THRESHOLD:
            return r[t.JsonMapping].fail(
                f"OAuth2 request failed with status {response.status_code}",
            )
        match response.body:
            case dict() as token_dict:
                return r[t.JsonMapping].ok(token_dict)
            case str() as body_str:
                return r[t.JsonMapping].ok(
                    u.json_mapping_adapter().validate_json(body_str),
                )
            case _:
                return r[t.JsonMapping].fail("Empty or invalid OAuth response body")

    def _extract_access_token(self, token_data: t.JsonMapping) -> p.Result[str]:
        """Store and return the access token carried by a token response.

        Args:
            token_data: Parsed OAuth2 token response mapping.

        Returns:
            Result succeeding with the access token, or failing when the
            response carries no valid token.

        """
        match token_data.get("access_token"):
            case str() as access_token_str if access_token_str:
                self._access_token = access_token_str
                match token_data.get("expires_in"):
                    case int() | float() as lifetime:
                        self._expires_at = (
                            monotonic()
                            + lifetime
                            - c.TapOracleOic.MIN_TOKEN_EXPIRY_BUFFER
                        )
                    case _:
                        self._expires_at = 0.0
                self.logger.info("OAuth2 access token obtained successfully")
                return r[str].ok(access_token_str)
            case _:
                return r[str].fail("No valid access token in response")


__all__: list[str] = ["FlextTapOracleOicAuthenticator"]
