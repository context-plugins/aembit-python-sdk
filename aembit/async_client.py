from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.access_authorization_event import AsyncAccessAuthorizationEvent
from .apis.access_condition_api import AsyncAccessConditionApi
from .apis.access_condition_v2 import AsyncAccessConditionV2
from .apis.access_policy_deprecated import AsyncAccessPolicyDeprecated
from .apis.access_policy_v2 import AsyncAccessPolicyV2
from .apis.agent_controller import AsyncAgentController
from .apis.audit_log import AsyncAuditLog
from .apis.auth_api import AsyncAuthApi
from .apis.client_workload import AsyncClientWorkload
from .apis.compliance import AsyncCompliance
from .apis.content_security_api import AsyncContentSecurityApi
from .apis.credential_provider_deprecated import AsyncCredentialProviderDeprecated
from .apis.credential_provider_integration import AsyncCredentialProviderIntegration
from .apis.credential_provider_v2 import AsyncCredentialProviderV2
from .apis.credentials import AsyncCredentials
from .apis.discovery_integration import AsyncDiscoveryIntegration
from .apis.discovery_server_workload_draft import AsyncDiscoveryServerWorkloadDraft
from .apis.health import AsyncHealth
from .apis.integration_api import AsyncIntegrationApi
from .apis.integration_v2 import AsyncIntegrationV2
from .apis.log_stream_api import AsyncLogStreamApi
from .apis.mfa_sign_on_policy import AsyncMfaSignOnPolicy
from .apis.policy import AsyncPolicy
from .apis.resource_set import AsyncResourceSet
from .apis.role import AsyncRole
from .apis.routing import AsyncRouting
from .apis.server_workload import AsyncServerWorkload
from .apis.sign_on_policy import AsyncSignOnPolicy
from .apis.sso_identity_provider import AsyncSsoIdentityProvider
from .apis.sso_sign_on_policy import AsyncSsoSignOnPolicy
from .apis.standalone_certificate_authority import AsyncStandaloneCertificateAuthority
from .apis.standalone_tls_decrypt import AsyncStandaloneTlsDecrypt
from .apis.tls_decrypt import AsyncTlsDecrypt
from .apis.trust_provider import AsyncTrustProvider
from .apis.trust_provider_secret import AsyncTrustProviderSecret
from .apis.user import AsyncUser
from .apis.workload_event import AsyncWorkloadEvent
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAembitClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncBearerAuthScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAembitClient(BaseAembitClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        bearer_auth: str | Callable[[], Awaitable[str]] | None = None,
        edge_api_auth: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AembitClient/v1 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "v1"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if bearer_auth is None:
            bearer_auth = os.environ.get("AEMBIT_BEARER_AUTH", "").strip() or None
        if edge_api_auth is None:
            edge_api_auth = os.environ.get("AEMBIT_EDGE_API_AUTH", "").strip() or None
        self._auth = AsyncAuthSchemes(
            bearer_auth=(
                AsyncBearerAuthScheme(bearer_auth) if bearer_auth is not None else UnconfiguredAuthScheme("bearer_auth")
            ),
            edge_api_auth=(
                AsyncBearerAuthScheme(edge_api_auth)
                if edge_api_auth is not None
                else UnconfiguredAuthScheme("edge_api_auth")
            ),
        )

    @cached_property
    def access_authorization_event(self) -> AsyncAccessAuthorizationEvent:
        return AsyncAccessAuthorizationEvent(self._raw_client, self._server)

    @cached_property
    def access_condition_api(self) -> AsyncAccessConditionApi:
        return AsyncAccessConditionApi(self._raw_client, self._server)

    @cached_property
    def access_condition_v2(self) -> AsyncAccessConditionV2:
        return AsyncAccessConditionV2(self._raw_client, self._server)

    @cached_property
    def access_policy_deprecated(self) -> AsyncAccessPolicyDeprecated:
        return AsyncAccessPolicyDeprecated(self._raw_client, self._server)

    @cached_property
    def access_policy_v2(self) -> AsyncAccessPolicyV2:
        return AsyncAccessPolicyV2(self._raw_client, self._server)

    @cached_property
    def agent_controller(self) -> AsyncAgentController:
        return AsyncAgentController(self._raw_client, self._server)

    @cached_property
    def audit_log(self) -> AsyncAuditLog:
        return AsyncAuditLog(self._raw_client, self._server)

    @cached_property
    def auth_api(self) -> AsyncAuthApi:
        return AsyncAuthApi(self._raw_client, self._server)

    @cached_property
    def client_workload(self) -> AsyncClientWorkload:
        return AsyncClientWorkload(self._raw_client, self._server)

    @cached_property
    def compliance(self) -> AsyncCompliance:
        return AsyncCompliance(self._raw_client, self._server)

    @cached_property
    def content_security_api(self) -> AsyncContentSecurityApi:
        return AsyncContentSecurityApi(self._raw_client, self._server)

    @cached_property
    def credential_provider_deprecated(self) -> AsyncCredentialProviderDeprecated:
        return AsyncCredentialProviderDeprecated(self._raw_client, self._server)

    @cached_property
    def credential_provider_integration(self) -> AsyncCredentialProviderIntegration:
        return AsyncCredentialProviderIntegration(self._raw_client, self._server)

    @cached_property
    def credential_provider_v2(self) -> AsyncCredentialProviderV2:
        return AsyncCredentialProviderV2(self._raw_client, self._server)

    @cached_property
    def credentials(self) -> AsyncCredentials:
        return AsyncCredentials(self._raw_client, self._server, self._auth)

    @cached_property
    def discovery_integration(self) -> AsyncDiscoveryIntegration:
        return AsyncDiscoveryIntegration(self._raw_client, self._server)

    @cached_property
    def discovery_server_workload_draft(self) -> AsyncDiscoveryServerWorkloadDraft:
        return AsyncDiscoveryServerWorkloadDraft(self._raw_client, self._server)

    @cached_property
    def health(self) -> AsyncHealth:
        return AsyncHealth(self._raw_client, self._server)

    @cached_property
    def integration_api(self) -> AsyncIntegrationApi:
        return AsyncIntegrationApi(self._raw_client, self._server)

    @cached_property
    def integration_v2(self) -> AsyncIntegrationV2:
        return AsyncIntegrationV2(self._raw_client, self._server)

    @cached_property
    def log_stream_api(self) -> AsyncLogStreamApi:
        return AsyncLogStreamApi(self._raw_client, self._server)

    @cached_property
    def mfa_sign_on_policy(self) -> AsyncMfaSignOnPolicy:
        return AsyncMfaSignOnPolicy(self._raw_client, self._server)

    @cached_property
    def policy(self) -> AsyncPolicy:
        return AsyncPolicy(self._raw_client, self._server)

    @cached_property
    def resource_set(self) -> AsyncResourceSet:
        return AsyncResourceSet(self._raw_client, self._server)

    @cached_property
    def role(self) -> AsyncRole:
        return AsyncRole(self._raw_client, self._server)

    @cached_property
    def routing(self) -> AsyncRouting:
        return AsyncRouting(self._raw_client, self._server)

    @cached_property
    def sso_identity_provider(self) -> AsyncSsoIdentityProvider:
        return AsyncSsoIdentityProvider(self._raw_client, self._server)

    @cached_property
    def sso_sign_on_policy(self) -> AsyncSsoSignOnPolicy:
        return AsyncSsoSignOnPolicy(self._raw_client, self._server)

    @cached_property
    def server_workload(self) -> AsyncServerWorkload:
        return AsyncServerWorkload(self._raw_client, self._server)

    @cached_property
    def sign_on_policy(self) -> AsyncSignOnPolicy:
        return AsyncSignOnPolicy(self._raw_client, self._server)

    @cached_property
    def standalone_certificate_authority(self) -> AsyncStandaloneCertificateAuthority:
        return AsyncStandaloneCertificateAuthority(self._raw_client, self._server)

    @cached_property
    def standalone_tls_decrypt(self) -> AsyncStandaloneTlsDecrypt:
        return AsyncStandaloneTlsDecrypt(self._raw_client, self._server)

    @cached_property
    def tls_decrypt(self) -> AsyncTlsDecrypt:
        return AsyncTlsDecrypt(self._raw_client, self._server)

    @cached_property
    def trust_provider(self) -> AsyncTrustProvider:
        return AsyncTrustProvider(self._raw_client, self._server)

    @cached_property
    def trust_provider_secret(self) -> AsyncTrustProviderSecret:
        return AsyncTrustProviderSecret(self._raw_client, self._server)

    @cached_property
    def user(self) -> AsyncUser:
        return AsyncUser(self._raw_client, self._server)

    @cached_property
    def workload_event(self) -> AsyncWorkloadEvent:
        return AsyncWorkloadEvent(self._raw_client, self._server)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAembitClient
