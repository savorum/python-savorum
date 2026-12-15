from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="StepAmountReview")



@_attrs_define
class StepAmountReview:
    """ 
        Attributes:
            amounts (list[str] | None):
            resolved (bool):
            step_id (str):
            step_number (int):
            text (str):
            ingredient_refs (list[str] | None | Unset):
            section_title (str | Unset):
     """

    amounts: list[str] | None
    resolved: bool
    step_id: str
    step_number: int
    text: str
    ingredient_refs: list[str] | None | Unset = UNSET
    section_title: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        amounts: list[str] | None
        if isinstance(self.amounts, list):
            amounts = self.amounts


        else:
            amounts = self.amounts

        resolved = self.resolved

        step_id = self.step_id

        step_number = self.step_number

        text = self.text

        ingredient_refs: list[str] | None | Unset
        if isinstance(self.ingredient_refs, Unset):
            ingredient_refs = UNSET
        elif isinstance(self.ingredient_refs, list):
            ingredient_refs = self.ingredient_refs


        else:
            ingredient_refs = self.ingredient_refs

        section_title = self.section_title


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "amounts": amounts,
            "resolved": resolved,
            "step_id": step_id,
            "step_number": step_number,
            "text": text,
        })
        if ingredient_refs is not UNSET:
            field_dict["ingredient_refs"] = ingredient_refs
        if section_title is not UNSET:
            field_dict["section_title"] = section_title

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_amounts(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                amounts_type_0 = cast(list[str], data)

                return amounts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        amounts = _parse_amounts(d.pop("amounts"))


        resolved = d.pop("resolved")

        step_id = d.pop("step_id")

        step_number = d.pop("step_number")

        text = d.pop("text")

        def _parse_ingredient_refs(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                ingredient_refs_type_0 = cast(list[str], data)

                return ingredient_refs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        ingredient_refs = _parse_ingredient_refs(d.pop("ingredient_refs", UNSET))


        section_title = d.pop("section_title", UNSET)

        step_amount_review = cls(
            amounts=amounts,
            resolved=resolved,
            step_id=step_id,
            step_number=step_number,
            text=text,
            ingredient_refs=ingredient_refs,
            section_title=section_title,
        )


        step_amount_review.additional_properties = d
        return step_amount_review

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
