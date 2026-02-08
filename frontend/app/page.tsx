'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/context/AuthContext';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/Card';
import { Button } from '@/components/ui/Button';
import { Input } from '@/components/ui/Input';
import { api } from '@/lib/api';
import { LoadingSpinner } from '@/components/ui/LoadingSpinner';
import ProtectedRoute from '@/components/ProtectedRoute';

export default function DashboardPage() {
  const [todos, setTodos] = useState<any[]>([]);
  const [newTodo, setNewTodo] = useState('');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [deletingId, setDeletingId] = useState<string | null>(null);
  const router = useRouter();
  const { user } = useAuth();

  useEffect(() => {
    fetchTodos();
  }, []);

  const fetchTodos = async () => {
    try {
      setLoading(true);
      const response = await api.getTodos();
      setTodos(response.data);
    } catch (err: any) {
      setError(err.message || 'Failed to fetch todos');
    } finally {
      setLoading(false);
    }
  };

  const handleAddTodo = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!newTodo.trim()) return;

    try {
      const response = await api.createTodo({ title: newTodo });
      setTodos([response.data, ...todos]);
      setNewTodo('');
    } catch (err: any) {
      setError(err.message || 'Failed to add todo');
    }
  };

  const toggleTodo = async (id: string, completed: boolean) => {
    try {
      const response = await api.updateTodo(id, { completed: !completed });
      setTodos(todos.map(todo => 
        todo.id === id ? response.data : todo
      ));
    } catch (err: any) {
      setError(err.message || 'Failed to update todo');
    }
  };

  const deleteTodo = async (id: string) => {
    if (window.confirm('Are you sure you want to delete this todo?')) {
      try {
        setDeletingId(id);
        await api.deleteTodo(id);
        setTodos(todos.filter(todo => todo.id !== id));
      } catch (err: any) {
        setError(err.message || 'Failed to delete todo');
      } finally {
        setDeletingId(null);
      }
    }
  };

  return (
    <ProtectedRoute>
      <div className="container mx-auto py-8 px-4 max-w-4xl">
        <header className="mb-8">
          <h1 className="text-3xl font-bold">Welcome, {user?.email}</h1>
          <p className="text-muted-foreground">Manage your tasks efficiently</p>
        </header>

        <Card className="mb-8">
          <CardHeader>
            <CardTitle>Add New Todo</CardTitle>
          </CardHeader>
          <CardContent>
            <form onSubmit={handleAddTodo} className="flex gap-2">
              <Input
                value={newTodo}
                onChange={(e) => setNewTodo(e.target.value)}
                placeholder="What needs to be done?"
                className="flex-1"
              />
              <Button type="submit">Add</Button>
            </form>
          </CardContent>
        </Card>

        {error && (
          <div className="mb-4 p-3 bg-destructive/10 border border-destructive rounded-md text-destructive mb-6">
            {error}
          </div>
        )}

        {loading ? (
          <div className="flex justify-center items-center h-32">
            <LoadingSpinner size="md" />
          </div>
        ) : (
          <div className="space-y-4">
            <div className="flex justify-between items-center">
              <h2 className="text-xl font-semibold">Your Todos ({todos.length})</h2>
              {todos.length > 0 && (
                <Button variant="outline" size="sm" onClick={fetchTodos}>
                  Refresh
                </Button>
              )}
            </div>
            
            {todos.length === 0 ? (
              <Card>
                <CardContent className="py-12 text-center">
                  <p className="text-muted-foreground">No todos yet. Add one above!</p>
                </CardContent>
              </Card>
            ) : (
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {todos.map((todo) => (
                  <Card key={todo.id} className={`${todo.completed ? 'opacity-70 bg-muted' : ''}`}>
                    <CardContent className="p-4 flex items-start justify-between">
                      <div className="flex items-start space-x-3 flex-1 min-w-0">
                        <input
                          type="checkbox"
                          checked={todo.completed}
                          onChange={() => toggleTodo(todo.id, todo.completed)}
                          className="mt-1 h-4 w-4 rounded border-gray-300 text-blue-600 focus:ring-blue-500 cursor-pointer"
                        />
                        <div className="flex-1 min-w-0">
                          <h3 className={`font-medium truncate ${todo.completed ? 'line-through text-muted-foreground' : ''}`}>
                            {todo.title}
                          </h3>
                          <p className="text-xs text-muted-foreground mt-1">
                            Created: {new Date(todo.created_at).toLocaleDateString()}
                          </p>
                          {todo.updated_at && todo.updated_at !== todo.created_at && (
                            <p className="text-xs text-muted-foreground">
                              Updated: {new Date(todo.updated_at).toLocaleDateString()}
                            </p>
                          )}
                        </div>
                      </div>
                      <Button
                        variant="destructive"
                        size="sm"
                        onClick={() => deleteTodo(todo.id)}
                        disabled={deletingId === todo.id}
                      >
                        {deletingId === todo.id ? (
                          <LoadingSpinner size="sm" className="mr-1" />
                        ) : null}
                        Delete
                      </Button>
                    </CardContent>
                  </Card>
                ))}
              </div>
            )}
          </div>
        )}
      </div>
    </ProtectedRoute>
  );
}