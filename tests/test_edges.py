"""Behavioral edge cases beyond the instructor's six original tests."""
from python_exercises import (
    ToDo,
    difference_set,
    find_duplicates,
    flatten_list_once,
    merge_dicts,
    square_tuple,
)


def test_duplicates_empty_and_repeated_values_do_not_mutate_input():
    assert find_duplicates([]) == []
    values = ["a", "b", "a", "a", "b"]
    assert set(find_duplicates(values)) == {"a", "b"}
    assert values == ["a", "b", "a", "a", "b"]


def test_set_difference_is_directional_and_non_mutating():
    a, b = {1, 2}, {2, 3}
    assert difference_set(a, b) == {1}
    assert difference_set(b, a) == {3}
    assert a == {1, 2} and b == {2, 3}
    assert difference_set(set(), b) == set()


def test_square_tuple_preserves_order_and_tuple_type():
    result = square_tuple((-2, 0, 1.5))
    assert result == (4, 0, 2.25)
    assert isinstance(result, tuple)


def test_merge_dicts_handles_zero_empty_and_preserves_inputs():
    d1, d2 = {"x": 0, "y": -2}, {"x": 3, "y": 2, "z": 1}
    assert merge_dicts(d1, d2) == {"x": 3, "y": 0, "z": 1}
    assert d1 == {"x": 0, "y": -2}
    assert d2 == {"x": 3, "y": 2, "z": 1}
    assert merge_dicts({}, {}) == {}
    assert merge_dicts(d1, {}) is not d1


def test_todo_instances_and_returned_lists_are_independent():
    first, second = ToDo(), ToDo()
    first.add_task("read")
    returned = first.list_tasks()
    returned.append("external")
    assert first.list_tasks() == ["read"]
    assert second.list_tasks() == []


def test_todo_remove_missing_and_duplicate_tasks():
    todo = ToDo()
    todo.remove_task("absent")
    todo.add_task("read")
    todo.add_task("read")
    todo.remove_task("read")
    assert todo.list_tasks() == ["read"]
    todo.remove_task("absent")
    assert todo.list_tasks() == ["read"]


def test_flatten_only_one_level_and_preserve_input():
    nested = [[1, [2, 3]], (4, 5), [], "text"]
    assert flatten_list_once(nested) == [1, [2, 3], (4, 5), "text"]
    assert nested == [[1, [2, 3]], (4, 5), [], "text"]
