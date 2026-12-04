from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.step import Step





T = TypeVar("T", bound="InstructionSection")



@_attrs_define
class InstructionSection:
    """ 
        Attributes:
            id (str):
            steps (list[Step]):
            title (str | Unset):
     """

    id: str
    steps: list[Step]
    title: str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.step import Step # noqa: PLC0415
        id = self.id

        steps = []
        for steps_item_data in self.steps:
            steps_item = steps_item_data.to_dict()
            steps.append(steps_item)



        title = self.title


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "steps": steps,
        })
        if title is not UNSET:
            field_dict["title"] = title

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.step import Step # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        steps = []
        _steps = d.pop("steps")
        for steps_item_data in (_steps):
            steps_item = Step.from_dict(steps_item_data)



            steps.append(steps_item)


        title = d.pop("title", UNSET)

        instruction_section = cls(
            id=id,
            steps=steps,
            title=title,
        )

        return instruction_section

