import pytest
from datetime import datetime
from main import TodoItem, TodoApp


class TestTodoItem:
    """Test cases for the TodoItem class"""

    def test_create_todo_item(self):
        """Test creating a new TodoItem with required parameters"""
        todo = TodoItem(1, "Test Title", "Test Description")
        
        assert todo.id == 1
        assert todo.title == "Test Title"
        assert todo.description == "Test Description"
        assert todo.completed is False
        assert isinstance(todo.created_at, datetime)
        assert isinstance(todo.updated_at, datetime)

    def test_create_todo_item_defaults(self):
        """Test creating a TodoItem with default parameters"""
        todo = TodoItem(2, "Test Title")
        
        assert todo.id == 2
        assert todo.title == "Test Title"
        assert todo.description == ""
        assert todo.completed is False

    def test_str_representation_incomplete(self):
        """Test string representation of an incomplete todo"""
        todo = TodoItem(1, "Test Title", "Test Description")
        
        expected = "[O] 1. Test Title - Test Description"
        assert str(todo) == expected

    def test_str_representation_complete(self):
        """Test string representation of a complete todo"""
        todo = TodoItem(1, "Test Title", "Test Description", completed=True)
        
        expected = "[X] 1. Test Title - Test Description"
        assert str(todo) == expected

    def test_mark_completed(self):
        """Test marking a todo as completed"""
        todo = TodoItem(1, "Test Title")
        
        assert todo.completed is False
        original_updated_at = todo.updated_at
        
        todo.mark_completed()
        
        assert todo.completed is True
        assert todo.updated_at > original_updated_at


class TestTodoApp:
    """Test cases for the TodoApp class"""

    def test_initial_state(self):
        """Test initial state of TodoApp"""
        app = TodoApp()
        
        assert len(app.todos) == 0
        assert app.next_id == 1

    def test_add_todo(self):
        """Test adding a new todo"""
        app = TodoApp()
        
        todo = app.add_todo("Test Title", "Test Description")
        
        assert len(app.todos) == 1
        assert app.todos[0].id == 1
        assert app.todos[0].title == "Test Title"
        assert app.todos[0].description == "Test Description"
        assert app.todos[0].completed is False
        assert app.next_id == 2

    def test_add_todo_without_description(self):
        """Test adding a todo without description"""
        app = TodoApp()
        
        todo = app.add_todo("Test Title")
        
        assert len(app.todos) == 1
        assert app.todos[0].title == "Test Title"
        assert app.todos[0].description == ""

    def test_add_todo_empty_title_error(self):
        """Test that adding a todo with empty title raises ValueError"""
        app = TodoApp()
        
        with pytest.raises(ValueError, match="Title cannot be empty"):
            app.add_todo("")

    def test_add_todo_whitespace_title_error(self):
        """Test that adding a todo with whitespace-only title raises ValueError"""
        app = TodoApp()
        
        with pytest.raises(ValueError, match="Title cannot be empty"):
            app.add_todo("   ")

    def test_get_todo_by_id_found(self):
        """Test getting a todo by ID that exists"""
        app = TodoApp()
        app.add_todo("Test Title", "Test Description")
        
        todo = app.get_todo_by_id(1)
        
        assert todo is not None
        assert todo.id == 1
        assert todo.title == "Test Title"

    def test_get_todo_by_id_not_found(self):
        """Test getting a todo by ID that doesn't exist"""
        app = TodoApp()
        app.add_todo("Test Title", "Test Description")
        
        todo = app.get_todo_by_id(999)
        
        assert todo is None

    def test_view_todos_with_items(self):
        """Test viewing todos when there are items"""
        app = TodoApp()
        app.add_todo("Test Title 1", "Test Description 1")
        app.add_todo("Test Title 2", "Test Description 2")
        
        todos = app.view_todos()
        
        assert len(todos) == 2

    def test_view_todos_empty(self):
        """Test viewing todos when there are no items"""
        app = TodoApp()
        
        todos = app.view_todos()
        
        assert len(todos) == 0

    def test_view_todos_show_completed_true(self):
        """Test viewing todos with show_completed=True"""
        app = TodoApp()
        app.add_todo("Test Title 1")
        app.add_todo("Test Title 2")
        app.mark_todo_complete(1)  # Mark first todo as complete
        
        todos = app.view_todos(show_completed=True)
        
        assert len(todos) == 2  # Should show both completed and incomplete

    def test_view_todos_show_completed_false(self):
        """Test viewing todos with show_completed=False"""
        app = TodoApp()
        app.add_todo("Test Title 1")
        app.add_todo("Test Title 2")
        app.mark_todo_complete(1)  # Mark first todo as complete
        
        todos = app.view_todos(show_completed=False)
        
        assert len(todos) == 1  # Should show only incomplete todos
        assert todos[0].id == 2

    def test_update_todo_success(self):
        """Test successfully updating a todo"""
        app = TodoApp()
        app.add_todo("Original Title", "Original Description")
        
        result = app.update_todo(1, "New Title", "New Description")
        
        assert result is True
        assert app.todos[0].title == "New Title"
        assert app.todos[0].description == "New Description"

    def test_update_todo_partial(self):
        """Test updating only title or description"""
        app = TodoApp()
        app.add_todo("Original Title", "Original Description")
        
        # Update only the title
        result = app.update_todo(1, title="New Title")
        
        assert result is True
        assert app.todos[0].title == "New Title"
        assert app.todos[0].description == "Original Description"

        # Reset and update only the description
        app.update_todo(1, title="New Title", description="Original Description")  # Reset description
        result = app.update_todo(1, description="Updated Description")
        
        assert result is True
        assert app.todos[0].title == "New Title"
        assert app.todos[0].description == "Updated Description"

    def test_update_todo_not_found(self):
        """Test updating a todo that doesn't exist"""
        app = TodoApp()
        app.add_todo("Test Title", "Test Description")
        
        result = app.update_todo(999, "New Title", "New Description")
        
        assert result is False

    def test_delete_todo_success(self):
        """Test successfully deleting a todo"""
        app = TodoApp()
        app.add_todo("Test Title 1", "Test Description 1")
        app.add_todo("Test Title 2", "Test Description 2")
        
        result = app.delete_todo(1)
        
        assert result is True
        assert len(app.todos) == 1
        assert app.todos[0].id == 2

    def test_delete_todo_not_found(self):
        """Test deleting a todo that doesn't exist"""
        app = TodoApp()
        app.add_todo("Test Title", "Test Description")
        
        result = app.delete_todo(999)
        
        assert result is False
        assert len(app.todos) == 1

    def test_mark_todo_complete_success(self):
        """Test successfully marking a todo as complete"""
        app = TodoApp()
        app.add_todo("Test Title", "Test Description")
        
        result = app.mark_todo_complete(1)
        
        assert result is True
        assert app.todos[0].completed is True

    def test_mark_todo_complete_already_complete(self):
        """Test marking a todo that's already complete"""
        app = TodoApp()
        app.add_todo("Test Title", "Test Description")
        app.mark_todo_complete(1)  # Mark as complete first
        
        # Capture print output would require mocking, so we just ensure it doesn't error
        result = app.mark_todo_complete(1)
        
        assert result is True
        assert app.todos[0].completed is True

    def test_mark_todo_complete_not_found(self):
        """Test marking a todo as complete that doesn't exist"""
        app = TodoApp()
        app.add_todo("Test Title", "Test Description")
        
        result = app.mark_todo_complete(999)
        
        assert result is False


if __name__ == "__main__":
    pytest.main()