from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="ExportBundleInput")



@_attrs_define
class ExportBundleInput:
    """ 
        Attributes:
            recipes (list[str]): Library entries to export, in the order they should appear in the bundle
     """

    recipes: list[str]





    def to_dict(self) -> dict[str, Any]:
        recipes = self.recipes




        field_dict: dict[str, Any] = {}

        field_dict.update({
            "recipes": recipes,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        recipes = cast(list[str], d.pop("recipes"))


        export_bundle_input = cls(
            recipes=recipes,
        )

        return export_bundle_input

