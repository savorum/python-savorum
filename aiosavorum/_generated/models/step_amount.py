from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.quantity import Quantity





T = TypeVar("T", bound="StepAmount")



@_attrs_define
class StepAmount:
    """ 
        Attributes:
            end (int):
            quantity (Quantity):
            start (int):
            group_size (int | Unset): On the first span of a compound measurement, the number of consecutive spans to
                display together, including this one. Keep the original group if any member cannot be displayed.
            ingredient_ref (str | Unset):
            preserve_wording (bool | Unset): When true, keep the original span and append the formatted quantity in
                parentheses. Otherwise replace the span with the formatted quantity.
     """

    end: int
    quantity: Quantity
    start: int
    group_size: int | Unset = UNSET
    ingredient_ref: str | Unset = UNSET
    preserve_wording: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.quantity import Quantity # noqa: PLC0415
        end = self.end

        quantity = self.quantity.to_dict()

        start = self.start

        group_size = self.group_size

        ingredient_ref = self.ingredient_ref

        preserve_wording = self.preserve_wording


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "end": end,
            "quantity": quantity,
            "start": start,
        })
        if group_size is not UNSET:
            field_dict["group_size"] = group_size
        if ingredient_ref is not UNSET:
            field_dict["ingredient_ref"] = ingredient_ref
        if preserve_wording is not UNSET:
            field_dict["preserve_wording"] = preserve_wording

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.quantity import Quantity # noqa: PLC0415
        d = dict(src_dict)
        end = d.pop("end")

        quantity = Quantity.from_dict(d.pop("quantity"))




        start = d.pop("start")

        group_size = d.pop("group_size", UNSET)

        ingredient_ref = d.pop("ingredient_ref", UNSET)

        preserve_wording = d.pop("preserve_wording", UNSET)

        step_amount = cls(
            end=end,
            quantity=quantity,
            start=start,
            group_size=group_size,
            ingredient_ref=ingredient_ref,
            preserve_wording=preserve_wording,
        )


        step_amount.additional_properties = d
        return step_amount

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
