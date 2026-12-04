from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="PrintMealPlanScope")



@_attrs_define
class PrintMealPlanScope:
    """ 
        Attributes:
            from_ (datetime.date): Inclusive start date (YYYY-MM-DD)
            to (datetime.date): Inclusive end date (YYYY-MM-DD)
            include_unscheduled (bool | Unset): Also include unscheduled meals
     """

    from_: datetime.date
    to: datetime.date
    include_unscheduled: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_.isoformat()

        to = self.to.isoformat()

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
        from_ = datetime.date.fromisoformat(d.pop("from"))




        to = datetime.date.fromisoformat(d.pop("to"))




        include_unscheduled = d.pop("include_unscheduled", UNSET)

        print_meal_plan_scope = cls(
            from_=from_,
            to=to,
            include_unscheduled=include_unscheduled,
        )

        return print_meal_plan_scope

