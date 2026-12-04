from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.invitation_preview_role import InvitationPreviewRole






T = TypeVar("T", bound="InvitationPreview")



@_attrs_define
class InvitationPreview:
    """ 
        Attributes:
            accepted (bool):
            library_id (str):
            library_name (str):
            role (InvitationPreviewRole):
     """

    accepted: bool
    library_id: str
    library_name: str
    role: InvitationPreviewRole
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        accepted = self.accepted

        library_id = self.library_id

        library_name = self.library_name

        role = self.role.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "accepted": accepted,
            "library_id": library_id,
            "library_name": library_name,
            "role": role,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        accepted = d.pop("accepted")

        library_id = d.pop("library_id")

        library_name = d.pop("library_name")

        role = InvitationPreviewRole(d.pop("role"))




        invitation_preview = cls(
            accepted=accepted,
            library_id=library_id,
            library_name=library_name,
            role=role,
        )


        invitation_preview.additional_properties = d
        return invitation_preview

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
