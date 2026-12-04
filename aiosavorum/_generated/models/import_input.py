from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.import_input_on_duplicate import ImportInputOnDuplicate
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.import_input_recipes_item import ImportInputRecipesItem





T = TypeVar("T", bound="ImportInput")



@_attrs_define
class ImportInput:
    """ 
        Attributes:
            recipes (list[ImportInputRecipesItem]): SREF recipe documents, each carrying its own sref version member
            on_duplicate (ImportInputOnDuplicate | Unset): Defaults to reject, which changes nothing and reports what was
                already here
     """

    recipes: list[ImportInputRecipesItem]
    on_duplicate: ImportInputOnDuplicate | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.import_input_recipes_item import ImportInputRecipesItem # noqa: PLC0415
        recipes = []
        for recipes_item_data in self.recipes:
            recipes_item = recipes_item_data.to_dict()
            recipes.append(recipes_item)



        on_duplicate: str | Unset = UNSET
        if not isinstance(self.on_duplicate, Unset):
            on_duplicate = self.on_duplicate.value



        field_dict: dict[str, Any] = {}

        field_dict.update({
            "recipes": recipes,
        })
        if on_duplicate is not UNSET:
            field_dict["on_duplicate"] = on_duplicate

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.import_input_recipes_item import ImportInputRecipesItem # noqa: PLC0415
        d = dict(src_dict)
        recipes = []
        _recipes = d.pop("recipes")
        for recipes_item_data in (_recipes):
            recipes_item = ImportInputRecipesItem.from_dict(recipes_item_data)



            recipes.append(recipes_item)


        _on_duplicate = d.pop("on_duplicate", UNSET)
        on_duplicate: ImportInputOnDuplicate | Unset
        if isinstance(_on_duplicate,  Unset):
            on_duplicate = UNSET
        else:
            on_duplicate = ImportInputOnDuplicate(_on_duplicate)




        import_input = cls(
            recipes=recipes,
            on_duplicate=on_duplicate,
        )

        return import_input

