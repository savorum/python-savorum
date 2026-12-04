from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.grocery_addition import GroceryAddition





T = TypeVar("T", bound="CreateGroceryItemsRequest")



@_attrs_define
class CreateGroceryItemsRequest:
    """ 
        Attributes:
            items (list[GroceryAddition]):
     """

    items: list[GroceryAddition]





    def to_dict(self) -> dict[str, Any]:
        from ..models.grocery_addition import GroceryAddition # noqa: PLC0415
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)




        field_dict: dict[str, Any] = {}

        field_dict.update({
            "items": items,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.grocery_addition import GroceryAddition # noqa: PLC0415
        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in (_items):
            items_item = GroceryAddition.from_dict(items_item_data)



            items.append(items_item)


        create_grocery_items_request = cls(
            items=items,
        )

        return create_grocery_items_request

