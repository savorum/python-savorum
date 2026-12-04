from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.ingredient import Ingredient





T = TypeVar("T", bound="IngredientSection")



@_attrs_define
class IngredientSection:
    """ 
        Attributes:
            id (str):
            ingredients (list[Ingredient]):
            title (str | Unset):
     """

    id: str
    ingredients: list[Ingredient]
    title: str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.ingredient import Ingredient # noqa: PLC0415
        id = self.id

        ingredients = []
        for ingredients_item_data in self.ingredients:
            ingredients_item = ingredients_item_data.to_dict()
            ingredients.append(ingredients_item)



        title = self.title


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "ingredients": ingredients,
        })
        if title is not UNSET:
            field_dict["title"] = title

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ingredient import Ingredient # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        ingredients = []
        _ingredients = d.pop("ingredients")
        for ingredients_item_data in (_ingredients):
            ingredients_item = Ingredient.from_dict(ingredients_item_data)



            ingredients.append(ingredients_item)


        title = d.pop("title", UNSET)

        ingredient_section = cls(
            id=id,
            ingredients=ingredients,
            title=title,
        )

        return ingredient_section

