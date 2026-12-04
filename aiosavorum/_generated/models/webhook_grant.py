from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.webhook_subscription import WebhookSubscription





T = TypeVar("T", bound="WebhookGrant")



@_attrs_define
class WebhookGrant:
    """ 
        Attributes:
            secret (str):
            subscription (WebhookSubscription):
     """

    secret: str
    subscription: WebhookSubscription
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_subscription import WebhookSubscription # noqa: PLC0415
        secret = self.secret

        subscription = self.subscription.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "secret": secret,
            "subscription": subscription,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_subscription import WebhookSubscription # noqa: PLC0415
        d = dict(src_dict)
        secret = d.pop("secret")

        subscription = WebhookSubscription.from_dict(d.pop("subscription"))




        webhook_grant = cls(
            secret=secret,
            subscription=subscription,
        )


        webhook_grant.additional_properties = d
        return webhook_grant

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
