from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.nutrient import Nutrient
  from ..models.nutrition_basis import NutritionBasis





T = TypeVar("T", bound="NutritionStatement")



@_attrs_define
class NutritionStatement:
    """ 
        Attributes:
            basis (NutritionBasis):
            nutrients (list[Nutrient]):
            note (str | Unset): Authored qualification of the whole statement
     """

    basis: NutritionBasis
    nutrients: list[Nutrient]
    note: str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.nutrient import Nutrient # noqa: PLC0415
        from ..models.nutrition_basis import NutritionBasis # noqa: PLC0415
        basis = self.basis.to_dict()

        nutrients = []
        for nutrients_item_data in self.nutrients:
            nutrients_item = nutrients_item_data.to_dict()
            nutrients.append(nutrients_item)



        note = self.note


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "basis": basis,
            "nutrients": nutrients,
        })
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.nutrient import Nutrient # noqa: PLC0415
        from ..models.nutrition_basis import NutritionBasis # noqa: PLC0415
        d = dict(src_dict)
        basis = NutritionBasis.from_dict(d.pop("basis"))




        nutrients = []
        _nutrients = d.pop("nutrients")
        for nutrients_item_data in (_nutrients):
            nutrients_item = Nutrient.from_dict(nutrients_item_data)



            nutrients.append(nutrients_item)


        note = d.pop("note", UNSET)

        nutrition_statement = cls(
            basis=basis,
            nutrients=nutrients,
            note=note,
        )

        return nutrition_statement

