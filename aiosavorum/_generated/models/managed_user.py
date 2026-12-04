from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="ManagedUser")



@_attrs_define
class ManagedUser:
    """ 
        Attributes:
            disabled (bool):
            display_name (str):
            id (str):
            instance_admin (bool):
     """

    disabled: bool
    display_name: str
    id: str
    instance_admin: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        disabled = self.disabled

        display_name = self.display_name

        id = self.id

        instance_admin = self.instance_admin


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "disabled": disabled,
            "display_name": display_name,
            "id": id,
            "instance_admin": instance_admin,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        disabled = d.pop("disabled")

        display_name = d.pop("display_name")

        id = d.pop("id")

        instance_admin = d.pop("instance_admin")

        managed_user = cls(
            disabled=disabled,
            display_name=display_name,
            id=id,
            instance_admin=instance_admin,
        )


        managed_user.additional_properties = d
        return managed_user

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
