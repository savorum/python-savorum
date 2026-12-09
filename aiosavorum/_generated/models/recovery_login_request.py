from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="RecoveryLoginRequest")



@_attrs_define
class RecoveryLoginRequest:
    """ 
        Attributes:
            code (str):
            login (str):
     """

    code: str
    login: str





    def to_dict(self) -> dict[str, Any]:
        code = self.code

        login = self.login


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "code": code,
            "login": login,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        login = d.pop("login")

        recovery_login_request = cls(
            code=code,
            login=login,
        )

        return recovery_login_request

