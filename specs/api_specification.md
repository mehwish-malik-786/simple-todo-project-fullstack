# FastAPI Backend API Specifications

## Overview
This document provides detailed specifications for all REST API endpoints in the Hackathon II Todo App backend built with FastAPI. All endpoints follow RESTful principles and implement proper authentication and authorization.

## Base URL
```
http://localhost:8000/api
```

## Authentication
All protected endpoints require JWT Bearer token authentication in the Authorization header:
```
Authorization: Bearer <jwt_token>
```

---

## Authentication Endpoints

### POST /api/auth/signup
Register a new user account.

#### Request
- **Method**: POST
- **Path**: `/api/auth/signup`
- **Content-Type**: `application/json`

##### Request Body
```json
{
  "email": "string",
  "name": "string",
  "password": "string"
}
```

**Fields:**
- `email` (string, required): User's email address (must be unique)
- `name` (string, required): User's full name
- `password` (string, required): User's password (minimum length enforced by system)

#### Responses
- **200 OK**: User successfully registered
  ```json
  {
    "id": "uuid-string",
    "email": "string",
    "name": "string",
    "is_active": true
  }
  ```
- **409 Conflict**: Email already registered
  ```json
  {
    "detail": "Email already registered"
  }
  ```

---

### POST /api/auth/login
Authenticate user and return access token.

#### Request
- **Method**: POST
- **Path**: `/api/auth/login`
- **Content-Type**: `application/x-www-form-urlencoded` or `application/json`

##### Request Body
```json
{
  "email": "string",
  "password": "string"
}
```

**Fields:**
- `email` (string, required): User's email address
- `password` (string, required): User's password

#### Responses
- **200 OK**: Login successful
  ```json
  {
    "access_token": "jwt-token-string",
    "token_type": "bearer"
  }
  ```
- **401 Unauthorized**: Incorrect email or password
  ```json
  {
    "detail": "Incorrect email or password"
  }
  ```

---

### GET /api/auth/me
Get current authenticated user details.

#### Request
- **Method**: GET
- **Path**: `/api/auth/me`
- **Authentication**: Required (JWT Bearer token)

#### Responses
- **200 OK**: Successfully retrieved user details
  ```json
  {
    "id": "uuid-string",
    "email": "string",
    "name": "string",
    "is_active": true
  }
  ```
- **401 Unauthorized**: Invalid or expired token
  ```json
  {
    "detail": "Could not validate credentials"
  }
  ```

---

## Todo Endpoints

### GET /api/todos
Retrieve all todos for the current authenticated user.

#### Request
- **Method**: GET
- **Path**: `/api/todos`
- **Authentication**: Required (JWT Bearer token)

#### Responses
- **200 OK**: Successfully retrieved todos
  ```json
  [
    {
      "id": "uuid-string",
      "title": "string",
      "description": "string or null",
      "completed": boolean,
      "user_id": "uuid-string"
    },
    ...
  ]
  ```
- **401 Unauthorized**: Invalid or expired token
  ```json
  {
    "detail": "Could not validate credentials"
  }
  ```

---

### POST /api/todos
Create a new todo for the current authenticated user.

#### Request
- **Method**: POST
- **Path**: `/api/todos`
- **Authentication**: Required (JWT Bearer token)
- **Content-Type**: `application/json`

##### Request Body
```json
{
  "title": "string",
  "description": "string or null"
}
```

**Fields:**
- `title` (string, required): Title of the todo (min 1 char, max 255 chars)
- `description` (string or null, optional): Detailed description of the todo (max 1000 chars)

#### Responses
- **200 OK**: Todo successfully created
  ```json
  {
    "id": "uuid-string",
    "title": "string",
    "description": "string or null",
    "completed": false,
    "user_id": "uuid-string"
  }
  ```
- **401 Unauthorized**: Invalid or expired token
  ```json
  {
    "detail": "Could not validate credentials"
  }
  ```

---

### PUT /api/todos/{todo_id}
Update an existing todo for the current authenticated user.

#### Request
- **Method**: PUT
- **Path**: `/api/todos/{todo_id}`
- **Authentication**: Required (JWT Bearer token)
- **Content-Type**: `application/json`

##### Path Parameter
- `todo_id` (UUID string, required): Unique identifier of the todo to update

##### Request Body
```json
{
  "title": "string or null",
  "description": "string or null",
  "completed": boolean or null
}
```

**Fields:**
- `title` (string or null, optional): New title for the todo (min 1 char, max 255 chars)
- `description` (string or null, optional): New description for the todo (max 1000 chars)
- `completed` (boolean or null, optional): New completion status

#### Responses
- **200 OK**: Todo successfully updated
  ```json
  {
    "id": "uuid-string",
    "title": "string",
    "description": "string or null",
    "completed": boolean,
    "user_id": "uuid-string"
  }
  ```
- **401 Unauthorized**: Invalid or expired token
  ```json
  {
    "detail": "Could not validate credentials"
  }
  ```
- **403 Forbidden**: Not authorized to update this todo
  ```json
  {
    "detail": "Not authorized to update this todo"
  }
  ```
- **404 Not Found**: Todo not found
  ```json
  {
    "detail": "Todo not found"
  }
  ```

---

### DELETE /api/todos/{todo_id}
Delete a specific todo for the current authenticated user.

#### Request
- **Method**: DELETE
- **Path**: `/api/todos/{todo_id}`
- **Authentication**: Required (JWT Bearer token)

##### Path Parameter
- `todo_id` (UUID string, required): Unique identifier of the todo to delete

#### Responses
- **200 OK**: Todo successfully deleted
  ```json
  {
    "message": "Todo deleted successfully"
  }
  ```
- **401 Unauthorized**: Invalid or expired token
  ```json
  {
    "detail": "Could not validate credentials"
  }
  ```
- **403 Forbidden**: Not authorized to delete this todo
  ```json
  {
    "detail": "Not authorized to delete this todo"
  }
  ```
- **404 Not Found**: Todo not found
  ```json
  {
    "detail": "Todo not found"
  }
  ```

---

### PATCH /api/todos/{todo_id}/complete
Toggle the completion status of a specific todo.

#### Request
- **Method**: PATCH
- **Path**: `/api/todos/{todo_id}/complete`
- **Authentication**: Required (JWT Bearer token)
- **Content-Type**: `application/json`

##### Path Parameter
- `todo_id` (UUID string, required): Unique identifier of the todo to update

##### Request Body
```json
{
  "completed": boolean
}
```

**Fields:**
- `completed` (boolean, required): New completion status for the todo

#### Responses
- **200 OK**: Todo completion status successfully updated
  ```json
  {
    "id": "uuid-string",
    "title": "string",
    "description": "string or null",
    "completed": boolean,
    "user_id": "uuid-string"
  }
  ```
- **401 Unauthorized**: Invalid or expired token
  ```json
  {
    "detail": "Could not validate credentials"
  }
  ```
- **403 Forbidden**: Not authorized to update this todo
  ```json
  {
    "detail": "Not authorized to update this todo"
  }
  ```
- **404 Not Found**: Todo not found
  ```json
  {
    "detail": "Todo not found"
  }
  ```

---

## Health Check Endpoint

### GET /
Root endpoint for health check.

#### Request
- **Method**: GET
- **Path**: `/`
- **Authentication**: Not required

#### Responses
- **200 OK**: Backend is running
  ```json
  {
    "message": "FastAPI Todo Backend is running!"
  }
  ```

---

## Security Considerations
1. All sensitive endpoints require JWT Bearer token authentication
2. User data is isolated by user_id - users can only access their own todos
3. Passwords are securely hashed using bcrypt
4. Access tokens expire after 30 minutes
5. All database operations are performed within secure sessions

## Error Handling
Common error responses across all endpoints:
- **401 Unauthorized**: Invalid or expired authentication token
- **403 Forbidden**: Insufficient permissions for the requested resource
- **404 Not Found**: Requested resource does not exist
- **409 Conflict**: Resource conflict (e.g., duplicate email during signup)
- **500 Internal Server Error**: Unexpected server error

## Data Models

### User Model
- `id`: UUID (primary key)
- `email`: String (unique, indexed)
- `name`: String
- `hashed_password`: String
- `is_active`: Boolean (default: true)
- `created_at`: DateTime
- `updated_at`: DateTime

### Todo Model
- `id`: UUID (primary key)
- `title`: String (min 1, max 255)
- `description`: String or null (max 1000)
- `completed`: Boolean (default: false)
- `user_id`: UUID (foreign key to User)
- `created_at`: DateTime
- `updated_at`: DateTime