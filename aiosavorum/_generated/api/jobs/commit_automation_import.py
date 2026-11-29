from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.account_problem import AccountProblem
from ...models.commit_automation_import_request import CommitAutomationImportRequest
from ...models.error_model import ErrorModel
from ...models.job_resource import JobResource
from typing import cast



def _get_kwargs(
    id: str,
    *,
    body: CommitAutomationImportRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/jobs/{id}/commit".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AccountProblem | ErrorModel | JobResource | None:
    if response.status_code == 200:
        response_200 = JobResource.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ErrorModel.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = AccountProblem.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = ErrorModel.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = ErrorModel.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = ErrorModel.from_dict(response.json())



        return response_409

    if response.status_code == 422:
        response_422 = ErrorModel.from_dict(response.json())



        return response_422

    if response.status_code == 500:
        response_500 = ErrorModel.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AccountProblem | ErrorModel | JobResource]:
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
    body: CommitAutomationImportRequest,

) -> Response[AccountProblem | ErrorModel | JobResource]:
    """ Commit a frozen import

     require-no-warnings refuses warning/error diagnostics; allow-warnings still refuses errors.
    Repeating commit returns the original import job. Duplicate policy is reject or skip; updates to
    existing recipes require the normal reviewed reconciliation flow.

    Args:
        id (str):
        body (CommitAutomationImportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountProblem | ErrorModel | JobResource]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CommitAutomationImportRequest,

) -> AccountProblem | ErrorModel | JobResource | None:
    """ Commit a frozen import

     require-no-warnings refuses warning/error diagnostics; allow-warnings still refuses errors.
    Repeating commit returns the original import job. Duplicate policy is reject or skip; updates to
    existing recipes require the normal reviewed reconciliation flow.

    Args:
        id (str):
        body (CommitAutomationImportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountProblem | ErrorModel | JobResource
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CommitAutomationImportRequest,

) -> Response[AccountProblem | ErrorModel | JobResource]:
    """ Commit a frozen import

     require-no-warnings refuses warning/error diagnostics; allow-warnings still refuses errors.
    Repeating commit returns the original import job. Duplicate policy is reject or skip; updates to
    existing recipes require the normal reviewed reconciliation flow.

    Args:
        id (str):
        body (CommitAutomationImportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountProblem | ErrorModel | JobResource]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CommitAutomationImportRequest,

) -> AccountProblem | ErrorModel | JobResource | None:
    """ Commit a frozen import

     require-no-warnings refuses warning/error diagnostics; allow-warnings still refuses errors.
    Repeating commit returns the original import job. Duplicate policy is reject or skip; updates to
    existing recipes require the normal reviewed reconciliation flow.

    Args:
        id (str):
        body (CommitAutomationImportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountProblem | ErrorModel | JobResource
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
