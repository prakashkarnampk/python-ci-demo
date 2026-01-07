import json
import pytest
from pathlib import Path
from unittest.mock import patch, MagicMock

import app


@pytest.fixture
def mock_todo_file(monkeypatch):
    """Fixture to use a temp file for todos."""
    temp_file = Path("test_todos.json")
    monkeypatch.setattr(app, "TODO_FILE", temp_file)
    yield temp_file
    if temp_file.exists():
        temp_file.unlink()


def test_add_todo(mock_todo_file):
    """Test adding a todo."""
    app.add_todo("Buy milk")
    
    todos = app.load_todos()
    assert len(todos) == 1
    assert todos[0]["task"] == "Buy milk"
    assert todos[0]["done"] is False


def test_list_todos_empty(mock_todo_file):
    """Test listing when no todos."""
    with patch("builtins.print") as mock_print:
        app.list_todos()
        mock_print.assert_called_once_with("📝 No todos yet!")


def test_complete_todo(mock_todo_file):
    """Test completing a todo."""
    app.add_todo("Buy milk")
    
    app.complete_todo(1)
    
    todos = app.load_todos()
    assert todos[0]["done"] is True


def test_main_help(capsys):
    """Test main() with no arguments."""
    with patch.object(app.sys, "argv", ["app.py"]):
        with pytest.raises(SystemExit):
            app.main()
        captured = capsys.readouterr()
        assert "Usage: python app.py [add|list|complete]" in captured.out


def test_main_add(capsys):
    """Test main() add command."""
    with patch.object(app.sys, "argv", ["app.py", "add", "Buy milk"]):
        app.main()
    captured = capsys.readouterr()
    assert "✅ Added: Buy milk" in captured.out
