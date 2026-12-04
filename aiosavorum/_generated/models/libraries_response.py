from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.library import Library





T = TypeVar("T", bound="LibrariesResponse")



@_attrs_define
class LibrariesResponse:
    """ 
        Attributes:
            libraries (list[Library]):
     """

    libraries: list[Library]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.library import Library # noqa: PLC0415
        libraries = []
        for libraries_item_data in self.libraries:
            libraries_item = libraries_item_data.to_dict()
            libraries.append(libraries_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "libraries": libraries,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.library import Library # noqa: PLC0415
        d = dict(src_dict)
        libraries = []
        _libraries = d.pop("libraries")
        for libraries_item_data in (_libraries):
            libraries_item = Library.from_dict(libraries_item_data)



            libraries.append(libraries_item)


        libraries_response = cls(
            libraries=libraries,
        )


        libraries_response.additional_properties = d
        return libraries_response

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
