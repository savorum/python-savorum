from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PrintMealPlanScope")



@_attrs_define
class PrintMealPlanScope:
    """ 
        Attributes:
            from_ (str): Inclusive start date (YYYY-MM-DD)
            to (str): Inclusive end date (YYYY-MM-DD)
            include_unscheduled (bool | Unset): Also include unscheduled meals
     """

    from_: str
    to: str
    include_unscheduled: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_

        to = self.to

        include_unscheduled = self.include_unscheduled


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "from": from_,
            "to": to,
        })
        if include_unscheduled is not UNSET:
            field_dict["include_unscheduled"] = include_unscheduled

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_ = d.pop("from")

        to = d.pop("to")

        include_unscheduled = d.pop("include_unscheduled", UNSET)

        print_meal_plan_scope = cls(
            from_=from_,
            to=to,
            include_unscheduled=include_unscheduled,
        )

        return print_meal_plan_scope

