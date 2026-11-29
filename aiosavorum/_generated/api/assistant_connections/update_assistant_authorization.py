from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.account_problem import AccountProblem
from ...models.assistant_approval_request import AssistantApprovalRequest
from ...models.assistant_approval_response import AssistantApprovalResponse
from ...models.error_model import ErrorModel
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: AssistantApprovalRequest,
    x_csrf_token: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_csrf_token, Unset):
        headers["X-CSRF-Token"] = x_csrf_token



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/account/authorization",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AccountProblem | AssistantApprovalResponse | ErrorModel:
    if response.status_code == 200:
        response_200 = AssistantApprovalResponse.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ErrorModel.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = AccountProblem.from_dict(response.json())



        return response_401

    response_default = AccountProblem.from_dict(response.json())



    return response_default



def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AccountProblem | AssistantApprovalResponse | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AssistantApprovalRequest,
    x_csrf_token: str | Unset = UNSET,

) -> Response[AccountProblem | AssistantApprovalResponse | ErrorModel]:
    """ Approve or deny a connection

     Requires browser sign-in within five minutes and CSRF. Access is limited to the selected library and
    read/write choice. Remember permits rotating refresh credentials until the instance policy's expiry.
    The browser never receives access or refresh tokens. Uses the persisted local-mode user when
    authentication is disabled. Otherwise an authenticated browser session is required, except for the
    current account and sign-in. Modifying authenticated requests require the current X-CSRF-Token.
    Credentials and responses must not be cached.

    Args:
        x_csrf_token (str | Unset):
        body (AssistantApprovalRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountProblem | AssistantApprovalResponse | ErrorModel]
     """


    kwargs = _get_kwargs(
        body=body,
x_csrf_token=x_csrf_token,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    body: AssistantApprovalRequest,
    x_csrf_token: str | Unset = UNSET,

) -> AccountProblem | AssistantApprovalResponse | ErrorModel | None:
    """ Approve or deny a connection

     Requires browser sign-in within five minutes and CSRF. Access is limited to the selected library and
    read/write choice. Remember permits rotating refresh credentials until the instance policy's expiry.
    The browser never receives access or refresh tokens. Uses the persisted local-mode user when
    authentication is disabled. Otherwise an authenticated browser session is required, except for the
    current account and sign-in. Modifying authenticated requests require the current X-CSRF-Token.
    Credentials and responses must not be cached.

    Args:
        x_csrf_token (str | Unset):
        body (AssistantApprovalRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountProblem | AssistantApprovalResponse | ErrorModel
     """


    return sync_detailed(
        client=client,
body=body,
x_csrf_token=x_csrf_token,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AssistantApprovalRequest,
    x_csrf_token: str | Unset = UNSET,

) -> Response[AccountProblem | AssistantApprovalResponse | ErrorModel]:
    """ Approve or deny a connection

     Requires browser sign-in within five minutes and CSRF. Access is limited to the selected library and
    read/write choice. Remember permits rotating refresh credentials until the instance policy's expiry.
    The browser never receives access or refresh tokens. Uses the persisted local-mode user when
    authentication is disabled. Otherwise an authenticated browser session is required, except for the
    current account and sign-in. Modifying authenticated requests require the current X-CSRF-Token.
    Credentials and responses must not be cached.

    Args:
        x_csrf_token (str | Unset):
        body (AssistantApprovalRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountProblem | AssistantApprovalResponse | ErrorModel]
     """


    kwargs = _get_kwargs(
        body=body,
x_csrf_token=x_csrf_token,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AssistantApprovalRequest,
    x_csrf_token: str | Unset = UNSET,

) -> AccountProblem | AssistantApprovalResponse | ErrorModel | None:
    """ Approve or deny a connection

     Requires browser sign-in within five minutes and CSRF. Access is limited to the selected library and
    read/write choice. Remember permits rotating refresh credentials until the instance policy's expiry.
    The browser never receives access or refresh tokens. Uses the persisted local-mode user when
    authentication is disabled. Otherwise an authenticated browser session is required, except for the
    current account and sign-in. Modifying authenticated requests require the current X-CSRF-Token.
    Credentials and responses must not be cached.

    Args:
        x_csrf_token (str | Unset):
        body (AssistantApprovalRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountProblem | AssistantApprovalResponse | ErrorModel
     """


    return (await asyncio_detailed(
        client=client,
body=body,
x_csrf_token=x_csrf_token,

    )).parsed
