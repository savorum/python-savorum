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





T = TypeVar("T", bound="BulkRecipeTagsRequest")



@_attrs_define
class BulkRecipeTagsRequest:
    """ 
        Attributes:
            items (list[BulkRecipeTarget]):
            add_tags (list[str] | None | Unset):
            remove_tags (list[str] | None | Unset):
     """

    items: list[BulkRecipeTarget]
    add_tags: list[str] | None | Unset = UNSET
    remove_tags: list[str] | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.bulk_recipe_target import BulkRecipeTarget # noqa: PLC0415
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)



        add_tags: list[str] | None | Unset
        if isinstance(self.add_tags, Unset):
            add_tags = UNSET
        elif isinstance(self.add_tags, list):
            add_tags = self.add_tags


        else:
            add_tags = self.add_tags

        remove_tags: list[str] | None | Unset
        if isinstance(self.remove_tags, Unset):
            remove_tags = UNSET
        elif isinstance(self.remove_tags, list):
            remove_tags = self.remove_tags


        else:
            remove_tags = self.remove_tags


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "items": items,
        })
        if add_tags is not UNSET:
            field_dict["add_tags"] = add_tags
        if remove_tags is not UNSET:
            field_dict["remove_tags"] = remove_tags

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bulk_recipe_target import BulkRecipeTarget # noqa: PLC0415
        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in (_items):
            items_item = BulkRecipeTarget.from_dict(items_item_data)



            items.append(items_item)


        def _parse_add_tags(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                add_tags_type_0 = cast(list[str], data)

                return add_tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        add_tags = _parse_add_tags(d.pop("add_tags", UNSET))


        def _parse_remove_tags(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                remove_tags_type_0 = cast(list[str], data)

                return remove_tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        remove_tags = _parse_remove_tags(d.pop("remove_tags", UNSET))


        bulk_recipe_tags_request = cls(
            items=items,
            add_tags=add_tags,
            remove_tags=remove_tags,
        )

        return bulk_recipe_tags_request

