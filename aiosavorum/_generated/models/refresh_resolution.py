from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.refresh_resolution_choice import RefreshResolutionChoice






T = TypeVar("T", bound="RefreshResolution")



@_attrs_define
class RefreshResolution:
    """ 
        Attributes:
            choice (RefreshResolutionChoice):
            path (str):
     """

    choice: RefreshResolutionChoice
    path: str





    def to_dict(self) -> dict[str, Any]:
        choice = self.choice.value

        path = self.path


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "choice": choice,
            "path": path,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        choice = RefreshResolutionChoice(d.pop("choice"))




        path = d.pop("path")

        refresh_resolution = cls(
            choice=choice,
            path=path,
        )

        return refresh_resolution

