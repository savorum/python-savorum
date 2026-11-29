from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.account_problem import AccountProblem
from ...models.error_model import ErrorModel
from ...models.recover_library_owner_response_200 import RecoverLibraryOwnerResponse200
from ...models.recover_library_request import RecoverLibraryRequest
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: str,
    *,
    body: RecoverLibraryRequest,
    x_csrf_token: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_csrf_token, Unset):
        headers["X-CSRF-Token"] = x_csrf_token



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/libraries/{id}/recover".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AccountProblem | ErrorModel | RecoverLibraryOwnerResponse200:
    if response.status_code == 200:
        response_200 = RecoverLibraryOwnerResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ErrorModel.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = AccountProblem.from_dict(response.json())



        return response_401

    response_default = AccountProblem.from_dict(response.json())



    return response_default



def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AccountProblem | ErrorModel | RecoverLibraryOwnerResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RecoverLibraryRequest,
    x_csrf_token: str | Unset = UNSET,

) -> Response[AccountProblem | ErrorModel | RecoverLibraryOwnerResponse200]:
    """ Recover library ownership

     Assigns an owner through audited administrator recovery. Uses the persisted local-mode user when
    authentication is disabled. Otherwise an authenticated browser session is required, except for the
    current account and sign-in. Modifying authenticated requests require the current X-CSRF-Token.
    Credentials and responses must not be cached.

    Args:
        id (str):
        x_csrf_token (str | Unset):
        body (RecoverLibraryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountProblem | ErrorModel | RecoverLibraryOwnerResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
x_csrf_token=x_csrf_token,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RecoverLibraryRequest,
    x_csrf_token: str | Unset = UNSET,

) -> AccountProblem | ErrorModel | RecoverLibraryOwnerResponse200 | None:
    """ Recover library ownership

     Assigns an owner through audited administrator recovery. Uses the persisted local-mode user when
    authentication is disabled. Otherwise an authenticated browser session is required, except for the
    current account and sign-in. Modifying authenticated requests require the current X-CSRF-Token.
    Credentials and responses must not be cached.

    Args:
        id (str):
        x_csrf_token (str | Unset):
        body (RecoverLibraryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountProblem | ErrorModel | RecoverLibraryOwnerResponse200
     """


    return sync_detailed(
        id=id,
client=client,
body=body,
x_csrf_token=x_csrf_token,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RecoverLibraryRequest,
    x_csrf_token: str | Unset = UNSET,

) -> Response[AccountProblem | ErrorModel | RecoverLibraryOwnerResponse200]:
    """ Recover library ownership

     Assigns an owner through audited administrator recovery. Uses the persisted local-mode user when
    authentication is disabled. Otherwise an authenticated browser session is required, except for the
    current account and sign-in. Modifying authenticated requests require the current X-CSRF-Token.
    Credentials and responses must not be cached.

    Args:
        id (str):
        x_csrf_token (str | Unset):
        body (RecoverLibraryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountProblem | ErrorModel | RecoverLibraryOwnerResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
x_csrf_token=x_csrf_token,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RecoverLibraryRequest,
    x_csrf_token: str | Unset = UNSET,

) -> AccountProblem | ErrorModel | RecoverLibraryOwnerResponse200 | None:
    """ Recover library ownership

     Assigns an owner through audited administrator recovery. Uses the persisted local-mode user when
    authentication is disabled. Otherwise an authenticated browser session is required, except for the
    current account and sign-in. Modifying authenticated requests require the current X-CSRF-Token.
    Credentials and responses must not be cached.

    Args:
        id (str):
        x_csrf_token (str | Unset):
        body (RecoverLibraryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountProblem | ErrorModel | RecoverLibraryOwnerResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
x_csrf_token=x_csrf_token,

    )).parsed
