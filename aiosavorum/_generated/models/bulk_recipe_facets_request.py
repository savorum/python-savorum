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





T = TypeVar("T", bound="BulkRecipeFacetsRequest")



@_attrs_define
class BulkRecipeFacetsRequest:
    """ 
        Attributes:
            items (list[BulkRecipeTarget]):
            add_facets (list[str] | None | Unset):
            remove_facets (list[str] | None | Unset):
     """

    items: list[BulkRecipeTarget]
    add_facets: list[str] | None | Unset = UNSET
    remove_facets: list[str] | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.bulk_recipe_target import BulkRecipeTarget # noqa: PLC0415
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)



        add_facets: list[str] | None | Unset
        if isinstance(self.add_facets, Unset):
            add_facets = UNSET
        elif isinstance(self.add_facets, list):
            add_facets = self.add_facets


        else:
            add_facets = self.add_facets

        remove_facets: list[str] | None | Unset
        if isinstance(self.remove_facets, Unset):
            remove_facets = UNSET
        elif isinstance(self.remove_facets, list):
            remove_facets = self.remove_facets


        else:
            remove_facets = self.remove_facets


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "items": items,
        })
        if add_facets is not UNSET:
            field_dict["add_facets"] = add_facets
        if remove_facets is not UNSET:
            field_dict["remove_facets"] = remove_facets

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


        def _parse_add_facets(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                add_facets_type_0 = cast(list[str], data)

                return add_facets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        add_facets = _parse_add_facets(d.pop("add_facets", UNSET))


        def _parse_remove_facets(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                remove_facets_type_0 = cast(list[str], data)

                return remove_facets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        remove_facets = _parse_remove_facets(d.pop("remove_facets", UNSET))


        bulk_recipe_facets_request = cls(
            items=items,
            add_facets=add_facets,
            remove_facets=remove_facets,
        )

        return bulk_recipe_facets_request

