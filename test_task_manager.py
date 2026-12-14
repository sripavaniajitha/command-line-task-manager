
import task_manager


def test_add_task(tmp_path, monkeypatch):
    monkeypatch.setattr(
        task_manager, "DATA_FILE", tmp_path / "tasks.json"
    )

    task_manager.add_task("Study Python", "2026-12-20")

    tasks = task_manager.load_tasks()

    assert len(tasks) == 1
    assert tasks[0]["title"] == "Study Python"
    assert tasks[0]["status"] == "pending"


def test_complete_task(tmp_path, monkeypatch):
    monkeypatch.setattr(
        task_manager, "DATA_FILE", tmp_path / "tasks.json"
    )

    task_manager.add_task("Complete project", "2026-12-20")
    task_manager.complete_task(1)

    tasks = task_manager.load_tasks()

    assert tasks[0]["status"] == "completed"


def test_filter_pending_tasks(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(
        task_manager, "DATA_FILE", tmp_path / "tasks.json"
    )

    task_manager.add_task("Task One", "2026-12-20")
    task_manager.add_task("Task Two", "2026-12-21")
    task_manager.complete_task(1)

    task_manager.list_tasks(status="pending")

    output = capsys.readouterr().out

    assert "Task Two" in output
    assert "Task One" not in output

