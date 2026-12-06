from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..oidc_identity_provider_dto import OidcIdentityProviderDto, OidcIdentityProviderDtoDict
from ..saml_identity_provider_dto import SamlIdentityProviderDto, SamlIdentityProviderDtoDict
from .sso_identity_provider_dto import SsoIdentityProviderDto, SsoIdentityProviderDtoDict

EntityAembitCloudSsoIdentityProviderApi: TypeAlias = Annotated[
    OidcIdentityProviderDto | SsoIdentityProviderDto | SamlIdentityProviderDto | Unknown,
    Field(union_mode="left_to_right"),
]
"""Individual SSO Identity Provider"""

EntityAembitCloudSsoIdentityProviderApiDict: TypeAlias = (
    OidcIdentityProviderDtoDict | SsoIdentityProviderDtoDict | SamlIdentityProviderDtoDict
)
