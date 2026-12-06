from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Tag

from ...core import Unknown, WireDiscriminator
from ..oidc_identity_provider_dto import OidcIdentityProviderDto, OidcIdentityProviderDtoDict
from ..saml_identity_provider_dto import SamlIdentityProviderDto, SamlIdentityProviderDtoDict

SsoIdentityProviderDto: TypeAlias = Annotated[
    Annotated[OidcIdentityProviderDto, Tag("OIDCv1")] | Annotated[SamlIdentityProviderDto, Tag("SAMLv2")] | Unknown,
    WireDiscriminator("type"),
]
"""Individual SSO Identity Provider"""

SsoIdentityProviderDtoDict: TypeAlias = OidcIdentityProviderDtoDict | SamlIdentityProviderDtoDict
