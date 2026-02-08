# FastAPI Backend API Specification Kit

## Document Information
- **Project**: Hackathon II Todo App
- **Component**: FastAPI Backend
- **Version**: 1.0.0
- **Date**: February 8, 2026
- **Format**: Markdown Spec-Kit

## Overview
This specification kit documents all REST API endpoints for the FastAPI backend of the Hackathon II Todo App. The API implements JWT-based authentication and ensures proper user isolation through mandatory user_id filtering.

## Base Configuration
- **Base URL**: `http://localhost:8000/api`
- **Authentication**: JWT Bearer Token
- **Content-Type**: `application/json`
- **Database**: Neon PostgreSQL with SQLModel ORM

---

## Endpoint Specifications

### Authentication Endpoints

#### POST /api/auth/signup
**Description**: Register a new user account with email, name, and password.

**Authentication**: Not required

**Request Body**:
```json
{
  "email": "user@example.com",
  "name": "John Doe",
  "password": "securePassword123"
}
```

**Response (200 OK)**:
```json
{
  "id": "a1b2c3d4-e5f6-7890-1234-567890abcdef",
  "email": "user@example.com",
  "name": "John Doe",
  "is_active": true
}
```

**Error Responses**:
- **409 Conflict**: Email already registered
- **422 Unprocessable Entity**: Invalid request body format

**Security Notes**:
- Passwords are securely hashed using bcrypt
- Email uniqueness is enforced at the database level

---

#### POST /api/auth/login
**Description**: Authenticate user credentials and return JWT access token.

**Authentication**: Not required

**Request Body**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Response (200 OK)**:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Error Responses**:
- **401 Unauthorized**: Incorrect email or password
- **422 Unprocessable Entity**: Invalid request body format

**Security Notes**:
- JWT tokens expire after 30 minutes
- Credentials are verified against hashed passwords

---

#### GET /api/auth/me
**Description**: Retrieve current authenticated user's profile information.

**Authentication**: Required (JWT Bearer Token)

**Headers**:
```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Response (200 OK)**:
```json
{
  "id": "a1b2c3d4-e5f6-7890-1234-567890abcdef",
  "email": "user@example.com",
  "name": "John Doe",
  "is_active": true
}
```

**Error Responses**:
- **401 Unauthorized**: Invalid or expired token

**Security Notes**:
- Validates JWT token signature and expiration
- Returns only public user information

---

### Todo Management Endpoints

#### GET /api/todos
**Description**: Retrieve all todos belonging to the authenticated user.

**Authentication**: Required (JWT Bearer Token)

**Headers**:
```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Query Parameters**: None

**Response (200 OK)**:
```json
[
  {
    "id": "b2c3d4e5-f678-9012-3456-7890abcdef12",
    "title": "Complete project proposal",
    "description": "Write and submit the project proposal document",
    "completed": false,
    "user_id": "a1b2c3d4-e5f6-7890-1234-567890abcdef"
  },
  {
    "id": "c3d4e5f6-7890-1234-5678-90abcdef1234",
    "title": "Review code changes",
    "description": "Review pull requests for the new feature",
    "completed": true,
    "user_id": "a1b2c3d4-e5f6-7890-1234-567890abcdef"
  }
]
```

**Error Responses**:
- **401 Unauthorized**: Invalid or expired token

**Security Notes**:
- Implements automatic user_id filtering to prevent unauthorized access
- Users can only retrieve their own todos

---

#### POST /api/todos
**Description**: Create a new todo for the authenticated user.

**Authentication**: Required (JWT Bearer Token)

**Headers**:
```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Request Body**:
```json
{
  "title": "New todo item",
  "description": "Detailed description of the todo item"
}
```

**Response (200 OK)**:
```json
{
  "id": "d4e5f678-9012-3456-7890-abcdef123456",
  "title": "New todo item",
  "description": "Detailed description of the todo item",
  "completed": false,
  "user_id": "a1b2c3d4-e5f6-7890-1234-567890abcdef"
}
```

**Error Responses**:
- **401 Unauthorized**: Invalid or expired token
- **422 Unprocessable Entity**: Invalid request body format

**Security Notes**:
- Automatically assigns the authenticated user's ID to the new todo
- Enforces title length constraints (1-255 characters)

---

#### PUT /api/todos/{todo_id}
**Description**: Update an existing todo for the authenticated user.

**Authentication**: Required (JWT Bearer Token)

**Headers**:
```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Path Parameters**:
- `todo_id` (UUID): Unique identifier of the todo to update

**Request Body**:
```json
{
  "title": "Updated todo title",
  "description": "Updated description",
  "completed": true
}
```

**Response (200 OK)**:
```json
{
  "id": "b2c3d4e5-f678-9012-3456-7890abcdef12",
  "title": "Updated todo title",
  "description": "Updated description",
  "completed": true,
  "user_id": "a1b2c3d4-e5f6-7890-1234-567890abcdef"
}
```

**Error Responses**:
- **401 Unauthorized**: Invalid or expired token
- **403 Forbidden**: Not authorized to update this todo
- **404 Not Found**: Todo not found
- **422 Unprocessable Entity**: Invalid request body format

**Security Notes**:
- Verifies that the todo belongs to the authenticated user
- Prevents unauthorized modifications to other users' todos

---

#### DELETE /api/todos/{todo_id}
**Description**: Delete a specific todo for the authenticated user.

**Authentication**: Required (JWT Bearer Token)

**Headers**:
```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Path Parameters**:
- `todo_id` (UUID): Unique identifier of the todo to delete

**Response (200 OK)**:
```json
{
  "message": "Todo deleted successfully"
}
```

**Error Responses**:
- **401 Unauthorized**: Invalid or expired token
- **403 Forbidden**: Not authorized to delete this todo
- **404 Not Found**: Todo not found

**Security Notes**:
- Verifies that the todo belongs to the authenticated user
- Prevents unauthorized deletion of other users' todos

---

#### PATCH /api/todos/{todo_id}/complete
**Description**: Toggle the completion status of a specific todo.

**Authentication**: Required (JWT Bearer Token)

**Headers**:
```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Path Parameters**:
- `todo_id` (UUID): Unique identifier of the todo to update

**Request Body**:
```json
{
  "completed": true
}
```

**Response (200 OK)**:
```json
{
  "id": "b2c3d4e5-f678-9012-3456-7890abcdef12",
  "title": "Complete project proposal",
  "description": "Write and submit the project proposal document",
  "completed": true,
  "user_id": "a1b2c3d4-e5f6-7890-1234-567890abcdef"
}
```

**Error Responses**:
- **401 Unauthorized**: Invalid or expired token
- **403 Forbidden**: Not authorized to update this todo
- **404 Not Found**: Todo not found
- **422 Unprocessable Entity**: Invalid request body format

**Security Notes**:
- Verifies that the todo belongs to the authenticated user
- Prevents unauthorized updates to other users' todos

---

### Health Check Endpoint

#### GET /
**Description**: Root endpoint for health check and status verification.

**Authentication**: Not required

**Response (200 OK)**:
```json
{
  "message": "FastAPI Todo Backend is running!"
}
```

---

## Security Implementation Details

### JWT Authentication
- **Algorithm**: HS256
- **Secret Key**: Stored in environment variable `BETTER_AUTH_SECRET`
- **Expiration**: 30 minutes
- **Header**: `Authorization: Bearer <token>`

### User Isolation
- All user-specific endpoints implement automatic user_id filtering
- Users can only access, modify, or delete their own data
- Authorization checks prevent cross-user data access

### Input Validation
- Request bodies validated using Pydantic models
- Title length constrained to 1-255 characters
- Description length constrained to 1000 characters
- Email format validation

### Error Handling
- Standardized error responses following HTTP status codes
- Detailed error messages for debugging
- No sensitive information exposed in error responses

## Database Schema

### User Table
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(255) NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Todo Table
```sql
CREATE TABLE todos (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title VARCHAR(255) NOT NULL CHECK (LENGTH(title) >= 1),
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    user_id UUID REFERENCES users(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Implementation Notes
- All endpoints follow RESTful principles
- Consistent response formats across all endpoints
- Proper HTTP status codes for all scenarios
- Comprehensive error handling
- Automatic database session management
- Proper cleanup of resources with context managers