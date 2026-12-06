from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.access_authorization_event import AccessAuthorizationEvent
from .apis.access_condition_api import AccessConditionApi
from .apis.access_condition_v2 import AccessConditionV2
from .apis.access_policy_deprecated import AccessPolicyDeprecated
from .apis.access_policy_v2 import AccessPolicyV2
from .apis.agent_controller import AgentController
from .apis.audit_log import AuditLog
from .apis.auth_api import AuthApi
from .apis.client_workload import ClientWorkload
from .apis.compliance import Compliance
from .apis.content_security_api import ContentSecurityApi
from .apis.credential_provider_deprecated import CredentialProviderDeprecated
from .apis.credential_provider_integration import CredentialProviderIntegration
from .apis.credential_provider_v2 import CredentialProviderV2
from .apis.credentials import Credentials
from .apis.discovery_integration import DiscoveryIntegration
from .apis.discovery_server_workload_draft import DiscoveryServerWorkloadDraft
from .apis.health import Health
from .apis.integration_api import IntegrationApi
from .apis.integration_v2 import IntegrationV2
from .apis.log_stream_api import LogStreamApi
from .apis.mfa_sign_on_policy import MfaSignOnPolicy
from .apis.policy import Policy
from .apis.resource_set import ResourceSet
from .apis.role import Role
from .apis.routing import Routing
from .apis.server_workload import ServerWorkload
from .apis.sign_on_policy import SignOnPolicy
from .apis.sso_identity_provider import SsoIdentityProvider
from .apis.sso_sign_on_policy import SsoSignOnPolicy
from .apis.standalone_certificate_authority import StandaloneCertificateAuthority
from .apis.standalone_tls_decrypt import StandaloneTlsDecrypt
from .apis.tls_decrypt import TlsDecrypt
from .apis.trust_provider import TrustProvider
from .apis.trust_provider_secret import TrustProviderSecret
from .apis.user import User
from .apis.workload_event import WorkloadEvent
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAembitClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    BearerAuthScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AembitClient(BaseAembitClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        bearer_auth: str | Callable[[], str] | None = None,
        edge_api_auth: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            bearer_auth=(
                BearerAuthScheme(bearer_auth) if bearer_auth is not None else UnconfiguredAuthScheme("bearer_auth")
            ),
            edge_api_auth=(
                BearerAuthScheme(edge_api_auth)
                if edge_api_auth is not None
                else UnconfiguredAuthScheme("edge_api_auth")
            ),
        )

    @cached_property
    def access_authorization_event(self) -> AccessAuthorizationEvent:
        return AccessAuthorizationEvent(self._raw_client, self._server)

    @cached_property
    def access_condition_api(self) -> AccessConditionApi:
        return AccessConditionApi(self._raw_client, self._server)

    @cached_property
    def access_condition_v2(self) -> AccessConditionV2:
        return AccessConditionV2(self._raw_client, self._server)

    @cached_property
    def access_policy_deprecated(self) -> AccessPolicyDeprecated:
        return AccessPolicyDeprecated(self._raw_client, self._server)

    @cached_property
    def access_policy_v2(self) -> AccessPolicyV2:
        return AccessPolicyV2(self._raw_client, self._server)

    @cached_property
    def agent_controller(self) -> AgentController:
        return AgentController(self._raw_client, self._server)

    @cached_property
    def audit_log(self) -> AuditLog:
        return AuditLog(self._raw_client, self._server)

    @cached_property
    def auth_api(self) -> AuthApi:
        return AuthApi(self._raw_client, self._server)

    @cached_property
    def client_workload(self) -> ClientWorkload:
        return ClientWorkload(self._raw_client, self._server)

    @cached_property
    def compliance(self) -> Compliance:
        return Compliance(self._raw_client, self._server)

    @cached_property
    def content_security_api(self) -> ContentSecurityApi:
        return ContentSecurityApi(self._raw_client, self._server)

    @cached_property
    def credential_provider_deprecated(self) -> CredentialProviderDeprecated:
        return CredentialProviderDeprecated(self._raw_client, self._server)

    @cached_property
    def credential_provider_integration(self) -> CredentialProviderIntegration:
        return CredentialProviderIntegration(self._raw_client, self._server)

    @cached_property
    def credential_provider_v2(self) -> CredentialProviderV2:
        return CredentialProviderV2(self._raw_client, self._server)

    @cached_property
    def credentials(self) -> Credentials:
        return Credentials(self._raw_client, self._server, self._auth)

    @cached_property
    def discovery_integration(self) -> DiscoveryIntegration:
        return DiscoveryIntegration(self._raw_client, self._server)

    @cached_property
    def discovery_server_workload_draft(self) -> DiscoveryServerWorkloadDraft:
        return DiscoveryServerWorkloadDraft(self._raw_client, self._server)

    @cached_property
    def health(self) -> Health:
        return Health(self._raw_client, self._server)

    @cached_property
    def integration_api(self) -> IntegrationApi:
        return IntegrationApi(self._raw_client, self._server)

    @cached_property
    def integration_v2(self) -> IntegrationV2:
        return IntegrationV2(self._raw_client, self._server)

    @cached_property
    def log_stream_api(self) -> LogStreamApi:
        return LogStreamApi(self._raw_client, self._server)

    @cached_property
    def mfa_sign_on_policy(self) -> MfaSignOnPolicy:
        return MfaSignOnPolicy(self._raw_client, self._server)

    @cached_property
    def policy(self) -> Policy:
        return Policy(self._raw_client, self._server)

    @cached_property
    def resource_set(self) -> ResourceSet:
        return ResourceSet(self._raw_client, self._server)

    @cached_property
    def role(self) -> Role:
        return Role(self._raw_client, self._server)

    @cached_property
    def routing(self) -> Routing:
        return Routing(self._raw_client, self._server)

    @cached_property
    def sso_identity_provider(self) -> SsoIdentityProvider:
        return SsoIdentityProvider(self._raw_client, self._server)

    @cached_property
    def sso_sign_on_policy(self) -> SsoSignOnPolicy:
        return SsoSignOnPolicy(self._raw_client, self._server)

    @cached_property
    def server_workload(self) -> ServerWorkload:
        return ServerWorkload(self._raw_client, self._server)

    @cached_property
    def sign_on_policy(self) -> SignOnPolicy:
        return SignOnPolicy(self._raw_client, self._server)

    @cached_property
    def standalone_certificate_authority(self) -> StandaloneCertificateAuthority:
        return StandaloneCertificateAuthority(self._raw_client, self._server)

    @cached_property
    def standalone_tls_decrypt(self) -> StandaloneTlsDecrypt:
        return StandaloneTlsDecrypt(self._raw_client, self._server)

    @cached_property
    def tls_decrypt(self) -> TlsDecrypt:
        return TlsDecrypt(self._raw_client, self._server)

    @cached_property
    def trust_provider(self) -> TrustProvider:
        return TrustProvider(self._raw_client, self._server)

    @cached_property
    def trust_provider_secret(self) -> TrustProviderSecret:
        return TrustProviderSecret(self._raw_client, self._server)

    @cached_property
    def user(self) -> User:
        return User(self._raw_client, self._server)

    @cached_property
    def workload_event(self) -> WorkloadEvent:
        return WorkloadEvent(self._raw_client, self._server)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AembitClient
