import importlib.util
from pathlib import Path


def load_tool_manager_module():
    module_path = Path(__file__).with_name("tool_manager.py")
    spec = importlib.util.spec_from_file_location("tool_manager_module", module_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_execute_tool_handles_time_request(monkeypatch):
    tool_manager = load_tool_manager_module()
    monkeypatch.setattr(tool_manager, "get_current_time", lambda: "01-01-24 12:00:00 PM")

    result = tool_manager.execute_tool("what time is it")

    assert result == "Current time now is: 01-01-24 12:00:00 PM"


def test_execute_tool_handles_dice_request(monkeypatch):
    tool_manager = load_tool_manager_module()
    monkeypatch.setattr(tool_manager, "roll_dice", lambda: 4)

    result = tool_manager.execute_tool("roll the dice")

    assert result == "Rolling a dice... You rolled a 4"


def test_execute_tool_handles_password_request(monkeypatch):
    tool_manager = load_tool_manager_module()
    monkeypatch.setattr(tool_manager, "generate_password", lambda length=12: "Abc!12345")

    result = tool_manager.execute_tool("generate password")

    assert result == "Generating a secure random password... Abc!12345"


def test_execute_tool_returns_none_for_unknown_input():
    tool_manager = load_tool_manager_module()

    result = tool_manager.execute_tool("hello there")

    assert result is None
