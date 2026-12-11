# API Contract Template

Agree this before parallel frontend/backend work. Keep frontend types in sync with every change.

## Conventions
- Base URL: `/api/v1`
- Auth: <session cookie / bearer token / none for demo>
- Error shape: `{ "error": { "code": "VALIDATION_ERROR", "message": "...", "fields": {} } }`
- Pagination: `?page=1&limit=20` -> `{ "items": [], "total": 0 }`

## Endpoints
### POST /api/v1/<resource>
- Purpose:
- Auth/role:
- Request body (types + validation rules):
- Success response (status + schema):
- Error responses (400 / 401 / 403 / 404 / 409 / 500 cases):

### GET /api/v1/<resource>/:id
- Purpose:
- Auth/role:
- Success response:
- Error responses:

## External / AI service calls
- Provider, model, timeout, retry policy, fallback behaviour, cost cap:
