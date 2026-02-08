# Authentication & Authorization Specification for FastAPI Backend

## Document Information
- **Project**: Hackathon II Todo App
- **Component**: FastAPI Backend Authentication System
- **Version**: 1.0.0
- **Date**: February 8, 2026
- **Format**: Markdown Spec-Kit

## Overview
This specification details the authentication and authorization mechanisms implemented in the FastAPI backend. The system uses JWT-based authentication with proper user isolation to ensure data security and privacy.

## Authentication Architecture

### JWT-Based Authentication Flow
1. User registers via `/api/auth/signup` endpoint
2. User logs in via `/api/auth/login` endpoint
3. JWT token is returned upon successful authentication
4. JWT token must be included in Authorization header for protected endpoints
5. Token is validated on each protected request
6. User identity is extracted from token claims

### Security Components
- **Password Hashing**: bcrypt with automatic context management
- **JWT Algorithm**: HS256 with configurable secret key
- **Token Expiration**: 30 minutes from issue time
- **Session Management**: SQLModel database sessions with dependency injection

## Authentication Endpoints

### User Registration (`POST /api/auth/signup`)
**Purpose**: Create new user accounts with secure password storage

**Request Format**:
```json
{
  "email": "user@example.com",
  "name": "Full Name",
  "password": "securePassword123"
}
```

**Security Measures**:
- Email uniqueness validation to prevent duplicate accounts
- Password hashing using bcrypt before database storage
- Input validation to prevent injection attacks
- Rate limiting considerations (implementation dependent)

**Response**:
```json
{
  "id": "uuid-string",
  "email": "user@example.com",
  "name": "Full Name",
  "is_active": true
}
```

### User Login (`POST /api/auth/login`)
**Purpose**: Authenticate user credentials and issue JWT access token

**Request Format**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Security Measures**:
- Secure credential comparison using bcrypt hash verification
- JWT token generation with expiration timestamp
- Constant-time comparison to prevent timing attacks
- Proper error messaging to avoid user enumeration

**Response**:
```json
{
  "access_token": "jwt-token-string",
  "token_type": "bearer"
}
```

### Get Current User (`GET /api/auth/me`)
**Purpose**: Retrieve authenticated user's profile information

**Authentication Required**: JWT Bearer Token

**Headers**:
```
Authorization: Bearer <jwt_token>
```

**Security Measures**:
- JWT token validation and signature verification
- Token expiration check
- User existence verification in database

**Response**:
```json
{
  "id": "uuid-string",
  "email": "user@example.com",
  "name": "Full Name",
  "is_active": true
}
```

## Authorization Framework

### JWT Token Validation
The system implements a centralized JWT validation mechanism:

```python
def get_current_user_from_token(credentials: HTTPAuthorizationCredentials = Depends(security), 
                               session: Session = Depends(get_session)) -> User:
```

**Validation Steps**:
1. Extract token from Authorization header
2. Decode JWT token with secret key
3. Verify token signature
4. Check token expiration
5. Validate user ID exists in database
6. Return user object for request processing

### User Isolation Mechanism
All user-specific endpoints implement mandatory user_id filtering:

#### Todo Retrieval (`GET /api/todos`)
```python
statement = select(Todo).where(Todo.user_id == current_user.id)
```

#### Todo Creation (`POST /api/todos`)
```python
db_todo = Todo(
    title=todo.title,
    description=todo.description,
    user_id=current_user.id  # Automatically assigned
)
```

#### Todo Modification (`PUT /api/todos/{todo_id}`)
```python
if db_todo.user_id != current_user.id:
    raise HTTPException(status_code=403, detail="Not authorized to update this todo")
```

## Security Best Practices Implemented

### Password Security
- **Hashing Algorithm**: bcrypt with automatic salt generation
- **Cost Factor**: Default bcrypt cost (adaptive to hardware)
- **Storage**: Hashed passwords stored, plaintext never stored

### JWT Security
- **Algorithm**: HS256 with strong secret key
- **Expiration**: Short-lived tokens (30 minutes)
- **Signing**: Cryptographically secure signing
- **Transmission**: HTTPS recommended in production

### Input Validation
- **Pydantic Models**: Strong typing and validation for all request bodies
- **SQL Injection Prevention**: Parameterized queries with SQLModel
- **XSS Prevention**: Proper output encoding in JSON responses

### Access Control
- **Role-Based Access**: Currently single user role with personal data access only
- **Resource Ownership**: Users can only access their own todos
- **Permission Checks**: Explicit authorization checks before data modification

## Error Handling & Security Responses

### Authentication Errors
- **401 Unauthorized**: Invalid or expired JWT token
- **401 Unauthorized**: Incorrect login credentials
- **409 Conflict**: Email already registered during signup

### Authorization Errors
- **403 Forbidden**: Attempt to access another user's data
- **404 Not Found**: Resource doesn't exist (to prevent user enumeration)

### Validation Errors
- **422 Unprocessable Entity**: Invalid request format or data

## Environment Configuration

### Required Environment Variables
```env
BETTER_AUTH_SECRET=your-super-secret-jwt-signing-key-here
```

### Security Recommendations
- Use strong, randomly generated secret keys in production
- Rotate secret keys periodically
- Store secrets in secure vault systems
- Enable HTTPS in production environments
- Implement rate limiting for authentication endpoints

## Compliance & Standards
- **JWT Standard**: RFC 7519 compliant token implementation
- **RESTful Design**: Follows REST architectural principles
- **OAuth 2.0 Bearer Token**: Compatible with OAuth 2.0 standards
- **OWASP Guidelines**: Follows OWASP authentication security recommendations

## Testing Considerations
- Unit tests for authentication flows
- Integration tests for authorization checks
- Security testing for JWT validation
- Penetration testing for access control mechanisms