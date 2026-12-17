# API Design – Notes

## 1. API
API (Application Programming Interface) allows two applications to communicate and exchange data.

## 2. REST
REST (Representational State Transfer) is an architectural style for designing APIs.

### Six REST Principles
1. Client-Server
2. Stateless
3. Cacheable
4. Uniform Interface
5. Layered System
6. Code on Demand (Optional)

## 3. API Endpoints
An endpoint is a specific URL used to access a resource.

Examples:
- `/jobs`
- `/users`
- `/documents`

## 4. HTTP Methods

| Method | Purpose |
|---|---|
| GET | Retrieve data |
| POST | Create data |
| PUT | Replace data |
| PATCH | Partially update data |
| DELETE | Delete data |

## 5. Request and Response

**Request:** Message sent by the client to the server.

**Response:** Message returned by the server.

Request parts:
- Method
- URL
- Headers
- Body

Response parts:
- Status code
- Headers
- Body

## 6. Important Status Codes

| Code | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 409 | Conflict |
| 422 | Validation Error |
| 500 | Internal Server Error |

## 7. API Design Rules
1. Use nouns for resource names.
2. Use plural names, such as `/jobs`.
3. Use HTTP methods for actions.
4. Use IDs for individual resources.
5. Return appropriate status codes.
6. Use JSON for data exchange.

## 8. Example Job API

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/jobs` | Get all jobs |
| GET | `/jobs/1` | Get one job |
| POST | `/jobs` | Create a job |
| PUT | `/jobs/1` | Replace a job |
| PATCH | `/jobs/1` | Update part of a job |
| DELETE | `/jobs/1` | Delete a job |

**Remember:**
- API = Communication
- REST = API design principles
- Endpoint = API URL
- JSON = Data exchange format
- HTTP methods = Actions