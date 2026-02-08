from fastapi import Depends, FastAPI, HTTPException, status, Body
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from database import create_db_and_tables, get_session
from models import User, Todo, UserCreate, UserRead, UserUpdate, TodoCreate, TodoRead, TodoUpdate, Token
from auth import authenticate_user, create_access_token, get_current_user_from_token, get_password_hash
from sqlmodel import Session, select
from typing import List
import os
from datetime import timedelta
import uuid


# Lifespan event to create database tables
@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


# Create FastAPI app
app = FastAPI(lifespan=lifespan)

# Add CORS middleware
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:3000")  # Default to common dev port
app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"],
    allow_headers=["*"],
)


@app.post("/api/auth/signup", response_model=UserRead)
def signup(user_data: UserCreate, session: Session = Depends(get_session)):
    """Register a new user"""
    # Check if user already exists
    existing_user = session.exec(select(User).where(User.email == user_data.email)).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )
    
    # Create new user
    hashed_password = get_password_hash(user_data.password)
    user = User(
        email=user_data.email,
        name=user_data.name,
        hashed_password=hashed_password
    )
    
    session.add(user)
    session.commit()
    session.refresh(user)
    
    return user


@app.post("/api/auth/login", response_model=Token)
def login(email: str = Body(...), password: str = Body(...), session: Session = Depends(get_session)):
    """Authenticate user and return access token"""
    user = authenticate_user(session, email, password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": str(user.id)}, expires_delta=access_token_expires
    )
    
    return {"access_token": access_token, "token_type": "bearer"}


@app.get("/api/auth/me", response_model=UserRead)
async def read_current_user(current_user: User = Depends(get_current_user_from_token)):
    """Get current authenticated user"""
    return current_user


@app.get("/api/todos", response_model=List[TodoRead])
async def read_todos(
    current_user: User = Depends(get_current_user_from_token),
    session: Session = Depends(get_session)
):
    """Get all todos for the current user"""
    statement = select(Todo).where(Todo.user_id == current_user.id)
    todos = session.exec(statement).all()
    return todos


@app.post("/api/todos", response_model=TodoRead)
async def create_todo(
    todo: TodoCreate,
    current_user: User = Depends(get_current_user_from_token),
    session: Session = Depends(get_session)
):
    """Create a new todo for the current user"""
    db_todo = Todo(
        title=todo.title,
        description=todo.description,
        user_id=current_user.id
    )

    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)

    return db_todo


@app.put("/api/todos/{todo_id}", response_model=TodoRead)
async def update_todo(
    todo_id: uuid.UUID,
    todo: TodoUpdate,
    current_user: User = Depends(get_current_user_from_token),
    session: Session = Depends(get_session)
):
    """Update a specific todo for the current user"""
    db_todo = session.get(Todo, todo_id)

    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    if db_todo.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this todo")

    # Update fields that were provided
    if todo.title is not None:
        db_todo.title = todo.title
    if todo.description is not None:
        db_todo.description = todo.description
    if todo.completed is not None:
        db_todo.completed = todo.completed

    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)

    return db_todo


@app.delete("/api/todos/{todo_id}")
async def delete_todo(
    todo_id: uuid.UUID,
    current_user: User = Depends(get_current_user_from_token),
    session: Session = Depends(get_session)
):
    """Delete a specific todo for the current user"""
    db_todo = session.get(Todo, todo_id)

    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    if db_todo.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this todo")

    session.delete(db_todo)
    session.commit()

    return {"message": "Todo deleted successfully"}


@app.patch("/api/todos/{todo_id}/complete", response_model=TodoRead)
async def toggle_todo_completion(
    todo_id: uuid.UUID,
    completed: bool,
    current_user: User = Depends(get_current_user_from_token),
    session: Session = Depends(get_session)
):
    """Toggle the completion status of a specific todo"""
    db_todo = session.get(Todo, todo_id)

    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    if db_todo.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this todo")

    db_todo.completed = completed

    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)

    return db_todo


@app.get("/")
def read_root():
    """Root endpoint for health check"""
    return {"message": "FastAPI Todo Backend is running!"}