from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.bulk_recipe_target import BulkRecipeTarget





T = TypeVar("T", bound="BulkRecipeBookRequest")



@_attrs_define
class BulkRecipeBookRequest:
    """ 
        Attributes:
            book_id (str):
            book_revision (int):
            items (list[BulkRecipeTarget]):
            member (bool | Unset): True to add the recipes to the book, false or omitted to remove them
     """

    book_id: str
    book_revision: int
    items: list[BulkRecipeTarget]
    member: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.bulk_recipe_target import BulkRecipeTarget # noqa: PLC0415
        book_id = self.book_id

        book_revision = self.book_revision

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)



        member = self.member


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "book_id": book_id,
            "book_revision": book_revision,
            "items": items,
        })
        if member is not UNSET:
            field_dict["member"] = member

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bulk_recipe_target import BulkRecipeTarget # noqa: PLC0415
        d = dict(src_dict)
        book_id = d.pop("book_id")

        book_revision = d.pop("book_revision")

        items = []
        _items = d.pop("items")
        for items_item_data in (_items):
            items_item = BulkRecipeTarget.from_dict(items_item_data)



            items.append(items_item)


        member = d.pop("member", UNSET)

        bulk_recipe_book_request = cls(
            book_id=book_id,
            book_revision=book_revision,
            items=items,
            member=member,
        )

        return bulk_recipe_book_request

