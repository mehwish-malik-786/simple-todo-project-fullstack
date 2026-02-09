"""
Test script to validate authentication endpoints in the Todo App backend
"""
import sys
import os
# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

import pytest
from fastapi.testclient import TestClient
from backend.main import app
from backend.database import create_db_and_tables, engine
from sqlmodel import Session, SQLModel, create_engine
from backend.models import User
import tempfile
import uuid


def test_auth_endpoints():
    """
    Test authentication endpoints for signup, login, and protected routes
    """
    # Create a temporary database for testing
    temp_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
    temp_db.close()

    # Change database URL for testing
    original_db_url = os.environ.get('DATABASE_URL')
    os.environ['DATABASE_URL'] = f'sqlite:///{temp_db.name}'

    # Recreate the engine and tables
    test_engine = create_engine(f'sqlite:///{temp_db.name}')
    SQLModel.metadata.create_all(test_engine)

    client = TestClient(app)

    # Test root endpoint
    response = client.get('/')
    assert response.status_code == 200
    print("✓ Root endpoint works correctly")

    # Test signup endpoint
    signup_response = client.post(
        "/api/auth/signup",
        json={
            "email": "test@example.com",
            "name": "Test User",
            "password": "securepassword123"
        }
    )
    assert signup_response.status_code == 200
    signup_data = signup_response.json()
    assert "id" in signup_data
    assert signup_data["email"] == "test@example.com"
    assert signup_data["name"] == "Test User"
    print("✓ Signup endpoint works correctly")

    # Test duplicate signup (should fail)
    duplicate_signup_response = client.post(
        "/api/auth/signup",
        json={
            "email": "test@example.com",  # Same email as before
            "name": "Another User",
            "password": "anotherpassword"
        }
    )
    assert duplicate_signup_response.status_code == 409  # Conflict
    print("✓ Duplicate signup correctly rejected")

    # Test login endpoint
    login_response = client.post(
        "/api/auth/login",
        data={
            "email": "test@example.com",
            "password": "securepassword123"
        }
    )
    assert login_response.status_code == 200
    login_data = login_response.json()
    assert "access_token" in login_data
    assert login_data["token_type"] == "bearer"
    token = login_data["access_token"]
    print("✓ Login endpoint works correctly")

    # Test login with wrong credentials (should fail)
    wrong_login_response = client.post(
        "/api/auth/login",
        data={
            "email": "test@example.com",
            "password": "wrongpassword"
        }
    )
    assert wrong_login_response.status_code == 401
    print("✓ Wrong credentials correctly rejected")

    # Test protected route (get current user)
    me_response = client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert me_response.status_code == 200
    me_data = me_response.json()
    assert me_data["email"] == "test@example.com"
    assert me_data["name"] == "Test User"
    print("✓ Protected route works correctly")

    # Test protected route without token (should fail)
    unauthorized_response = client.get("/api/auth/me")
    assert unauthorized_response.status_code == 403  # Should be 403 due to HTTPBearer
    print("✓ Unauthorized access correctly rejected")

    # Test creating a todo with authentication
    todo_response = client.post(
        "/api/todos",
        json={
            "title": "Test Todo",
            "description": "Test Description"
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    assert todo_response.status_code == 200
    todo_data = todo_response.json()
    assert todo_data["title"] == "Test Todo"
    assert todo_data["description"] == "Test Description"
    print("✓ Creating todo with authentication works correctly")

    # Restore original database URL
    if original_db_url:
        os.environ['DATABASE_URL'] = original_db_url
    else:
        if 'DATABASE_URL' in os.environ:
            del os.environ['DATABASE_URL']

    # Clean up temp database
    os.unlink(temp_db.name)

    print("\n✓ All authentication endpoint tests passed!")


if __name__ == "__main__":
    test_auth_endpoints()