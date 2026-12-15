from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="ImportPreviewStepIngredientsInput")



@_attrs_define
class ImportPreviewStepIngredientsInput:
    """ 
        Attributes:
            ingredient_refs (list[str] | None):
            step_id (str):
     """

    ingredient_refs: list[str] | None
    step_id: str





    def to_dict(self) -> dict[str, Any]:
        ingredient_refs: list[str] | None
        if isinstance(self.ingredient_refs, list):
            ingredient_refs = self.ingredient_refs


        else:
            ingredient_refs = self.ingredient_refs

        step_id = self.step_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "ingredient_refs": ingredient_refs,
            "step_id": step_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_ingredient_refs(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                ingredient_refs_type_0 = cast(list[str], data)

                return ingredient_refs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        ingredient_refs = _parse_ingredient_refs(d.pop("ingredient_refs"))


        step_id = d.pop("step_id")

        import_preview_step_ingredients_input = cls(
            ingredient_refs=ingredient_refs,
            step_id=step_id,
        )

        return import_preview_step_ingredients_input

