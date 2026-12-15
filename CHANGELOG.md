# Changelog

## 0.6.0

- Add `client.api.import_.update_import_preview_step_ingredients` to link ingredients to a step before importing a recipe with Core 0.12.0.
- Add typed step amount reviews to import previews and `step_amounts_as_written` to library entries for measures that remain unscaled.

## 0.5.0

- Add typed `step_amounts` and `step_ingredients` to recipe library entries from Savorum Core 0.11.0.
- Adopt Core's model names for generated authentication, recovery code, and passkey operations. Update imports such as `BeginProviderLoginBody` to `LoginInput` and `RenamePasskeyBody` to `RenamePasskeyRequest`.

## 0.4.0

- Require Savorum Core 0.10.0 or later. Account, token, invitation, and audit timestamps and the audit `since` and `until` filters are `datetime` values.
- Rename `AccountProblem` to `ErrorModel` and `Addition` to `GroceryAddition`, matching the API.

## 0.3.0

- Give clients a finite default timeout, `DEFAULT_TIMEOUT`: 30 seconds, with 10 seconds to connect. Pass `timeout` to change it.
- Fix revision parsing in API errors and event streams, connection callbacks, and `Retry-After` handling.
- Accept a rational microwave power percent, such as `100/3`, from the Savorum Core 0.9.0 contract.

## 0.2.0

- Add typed instance discovery, meal, cooking, and grocery review operations.
- Report event-stream connections and disconnections to subscribers.
- Add the Savorum Core 0.7.0 operations, including bulk facet assignment, multi-URL preview, and shopping list and meal plan print sources. The generated `preview_recipe_url` takes `PreviewURLInput`.

## 0.1.0

- Provide an async HTTPX2 client for local, self-hosted, and Savorum Cloud instances.
- Support personal tokens, library-scoped requests, and caller-owned HTTP clients.
- Read and write recipes with revision checks and idempotency keys. Read meal
  calendars, edit grocery lists, and paginate recipes, revisions, and books.
- Subscribe to library events with cursor-based reconnection and resync notifications.
- Expose the pinned OpenAPI client and raw requests for binary responses.
