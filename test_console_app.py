#!/usr/bin/env python3
"""Test script to verify the console todo application functionality"""

from main import TodoApp, TodoItem

def test_console_app():
    """Test the console todo application functionality"""
    print("Testing Console Todo Application...")
    
    # Create a new app instance
    app = TodoApp()
    
    # Test adding a todo
    print("\n1. Testing add_todo functionality...")
    todo = app.add_todo("Test Todo", "Test Description")
    assert len(app.todos) == 1
    assert todo.title == "Test Todo"
    assert todo.description == "Test Description"
    assert todo.completed == False
    print("   ✓ Todo added successfully")
    
    # Test viewing todos
    print("\n2. Testing view_todos functionality...")
    todos = app.view_todos()
    assert len(todos) == 1
    print("   ✓ Todos viewed successfully")
    
    # Test updating a todo
    print("\n3. Testing update_todo functionality...")
    result = app.update_todo(1, "Updated Todo", "Updated Description")
    assert result == True
    assert app.todos[0].title == "Updated Todo"
    assert app.todos[0].description == "Updated Description"
    print("   ✓ Todo updated successfully")
    
    # Test marking as complete
    print("\n4. Testing mark_todo_complete functionality...")
    result = app.mark_todo_complete(1)
    assert result == True
    assert app.todos[0].completed == True
    print("   ✓ Todo marked as complete successfully")
    
    # Test getting todo by ID
    print("\n5. Testing get_todo_by_id functionality...")
    todo = app.get_todo_by_id(1)
    assert todo is not None
    assert todo.id == 1
    print("   ✓ Todo retrieved by ID successfully")
    
    # Test deleting a todo
    print("\n6. Testing delete_todo functionality...")
    result = app.delete_todo(1)
    assert result == True
    assert len(app.todos) == 0
    print("   ✓ Todo deleted successfully")
    
    # Test error cases
    print("\n7. Testing error handling...")
    try:
        app.add_todo("")
        assert False, "Should have raised ValueError"
    except ValueError:
        print("   ✓ Empty title validation works")
    
    result = app.update_todo(999, "Non-existent Todo")
    assert result == False
    print("   ✓ Updating non-existent todo handled correctly")
    
    result = app.delete_todo(999)
    assert result == False
    print("   ✓ Deleting non-existent todo handled correctly")
    
    result = app.mark_todo_complete(999)
    assert result == False
    print("   ✓ Marking non-existent todo as complete handled correctly")
    
    print("\n✅ All console app tests passed!")
    

if __name__ == "__main__":
    test_console_app()