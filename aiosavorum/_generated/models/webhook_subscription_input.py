from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="WebhookSubscriptionInput")



@_attrs_define
class WebhookSubscriptionInput:
    """ 
        Attributes:
            enabled (bool):
            event_types (list[str]):
            name (str):
            url (str):
     """

    enabled: bool
    event_types: list[str]
    name: str
    url: str





    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        event_types = self.event_types



        name = self.name

        url = self.url


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "enabled": enabled,
            "event_types": event_types,
            "name": name,
            "url": url,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        event_types = cast(list[str], d.pop("event_types"))


        name = d.pop("name")

        url = d.pop("url")

        webhook_subscription_input = cls(
            enabled=enabled,
            event_types=event_types,
            name=name,
            url=url,
        )

        return webhook_subscription_input

