from datetime import datetime
from typing import List, Optional


class TodoItem:
    def __init__(self, id: int, title: str, description: str = "", completed: bool = False):
        self.id = id
        self.title = title
        self.description = description
        self.completed = completed
        self.created_at = datetime.now()
        self.updated_at = datetime.now()

    def __str__(self):
        status = "X" if self.completed else "O"
        return f"[{status}] {self.id}. {self.title} - {self.description}"

    def mark_completed(self):
        self.completed = True
        self.updated_at = datetime.now()


class TodoApp:
    def __init__(self):
        self.todos: List[TodoItem] = []
        self.next_id = 1

    def add_todo(self, title: str, description: str = "") -> TodoItem:
        """Add a new todo item"""
        if not title.strip():
            raise ValueError("Title cannot be empty")
        
        todo = TodoItem(self.next_id, title.strip(), description.strip())
        self.todos.append(todo)
        self.next_id += 1
        print(f"[V] Added todo: {todo.title}")
        return todo

    def delete_todo(self, todo_id: int) -> bool:
        """Delete a todo item by ID"""
        for i, todo in enumerate(self.todos):
            if todo.id == todo_id:
                del self.todos[i]
                print(f"[V] Deleted todo with ID: {todo_id}")
                return True
        print(f"[X] Todo with ID {todo_id} not found")
        return False

    def update_todo(self, todo_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """Update a todo item by ID"""
        for todo in self.todos:
            if todo.id == todo_id:
                if title is not None:
                    todo.title = title.strip()
                if description is not None:
                    todo.description = description.strip()
                todo.updated_at = datetime.now()
                print(f"[V] Updated todo with ID: {todo_id}")
                return True
        print(f"[X] Todo with ID {todo_id} not found")
        return False

    def view_todos(self, show_completed: bool = True) -> List[TodoItem]:
        """View all todo items"""
        if show_completed:
            filtered_todos = self.todos
        else:
            filtered_todos = [todo for todo in self.todos if not todo.completed]
        
        if not filtered_todos:
            print("No todos found.")
        else:
            print("\nYour Todo List:")
            print("-" * 50)
            for todo in filtered_todos:
                print(todo)
            print("-" * 50)
        
        return filtered_todos

    def mark_todo_complete(self, todo_id: int) -> bool:
        """Mark a todo item as complete by ID"""
        for todo in self.todos:
            if todo.id == todo_id:
                if todo.completed:
                    print(f"Todo with ID {todo_id} is already marked as complete.")
                else:
                    todo.mark_completed()
                    print(f"[V] Marked todo with ID {todo_id} as complete")
                return True
        print(f"[X] Todo with ID {todo_id} not found")
        return False

    def get_todo_by_id(self, todo_id: int) -> Optional[TodoItem]:
        """Get a specific todo by ID"""
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        return None


def display_menu():
    """Display the menu options"""
    print("\n" + "="*50)
    print("TODO APPLICATION - MENU")
    print("="*50)
    print("1. Add new todo")
    print("2. View all todos")
    print("3. View incomplete todos only")
    print("4. Update a todo")
    print("5. Mark a todo as complete")
    print("6. Delete a todo")
    print("7. Exit")
    print("="*50)


def get_user_choice():
    """Get and validate user choice"""
    while True:
        try:
            choice = input("Enter your choice (1-7): ").strip()
            if choice in ["1", "2", "3", "4", "5", "6", "7"]:
                return choice
            else:
                print("Invalid choice. Please enter a number between 1 and 7.")
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            exit(0)


def handle_add_todo(app: TodoApp):
    """Handle adding a new todo"""
    print("\n--- ADD NEW TODO ---")
    title = input("Enter todo title: ").strip()
    
    if not title:
        print("Title cannot be empty!")
        return
    
    description = input("Enter todo description (optional): ").strip()
    
    try:
        app.add_todo(title, description)
    except ValueError as e:
        print(f"Error: {e}")


def handle_view_todos(app: TodoApp, show_completed=True):
    """Handle viewing todos"""
    print("\n--- VIEW TODOS ---")
    app.view_todos(show_completed)


def handle_update_todo(app: TodoApp):
    """Handle updating a todo"""
    print("\n--- UPDATE TODO ---")
    try:
        todo_id = int(input("Enter the ID of the todo to update: "))
        
        # Check if todo exists
        todo = app.get_todo_by_id(todo_id)
        if not todo:
            print(f"Todo with ID {todo_id} not found.")
            return
        
        print(f"Current todo: {todo}")
        
        new_title = input(f"Enter new title (current: '{todo.title}', press Enter to keep current): ").strip()
        new_desc = input(f"Enter new description (current: '{todo.description}', press Enter to keep current): ").strip()
        
        # Prepare update parameters
        title_param = new_title if new_title else None
        desc_param = new_desc if new_desc else None
        
        # If both are empty strings, user wants to keep current values
        if new_title == "" and new_desc == "":
            print("No changes made.")
            return
        
        # If user pressed Enter without typing anything, keep current values
        if not new_title and not new_desc:
            print("No changes made.")
            return
            
        app.update_todo(todo_id, title_param, desc_param if new_desc else None)
    except ValueError:
        print("Invalid ID. Please enter a valid number.")


def handle_mark_complete(app: TodoApp):
    """Handle marking a todo as complete"""
    print("\n--- MARK TODO COMPLETE ---")
    try:
        todo_id = int(input("Enter the ID of the todo to mark as complete: "))
        app.mark_todo_complete(todo_id)
    except ValueError:
        print("Invalid ID. Please enter a valid number.")


def handle_delete_todo(app: TodoApp):
    """Handle deleting a todo"""
    print("\n--- DELETE TODO ---")
    try:
        todo_id = int(input("Enter the ID of the todo to delete: "))
        app.delete_todo(todo_id)
    except ValueError:
        print("Invalid ID. Please enter a valid number.")


def main():
    """Main function to run the todo application"""
    print("Welcome to the Todo Application!")
    
    app = TodoApp()
    
    # Add some sample todos for demonstration
    app.add_todo("Learn Python", "Complete Python basics tutorial")
    app.add_todo("Build Todo App", "Create a console-based todo application")
    app.add_todo("Deploy Application", "Deploy the application to cloud")
    
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == "1":
            handle_add_todo(app)
        elif choice == "2":
            handle_view_todos(app, show_completed=True)
        elif choice == "3":
            handle_view_todos(app, show_completed=False)
        elif choice == "4":
            handle_update_todo(app)
        elif choice == "5":
            handle_mark_complete(app)
        elif choice == "6":
            handle_delete_todo(app)
        elif choice == "7":
            print("\nThank you for using the Todo Application. Goodbye!")
            break


if __name__ == "__main__":
    main()
