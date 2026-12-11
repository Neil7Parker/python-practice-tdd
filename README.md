# Python Practice

Six Python exercises with PyTest:

- Find repeated values in a list.
- Find the difference between two sets.
- Square the numbers in a tuple.
- Merge dictionaries and add values for shared keys.
- Add, remove and list tasks with a `ToDo` class.
- Flatten a list by one level.

## Run the tests

Use Python 3.12 and run these commands in the project folder:

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

## Files

- `python_exercises.py`: functions and the `ToDo` class.
- `tests/test_all.py`: the six tests from the exercise.
- `tests/test_edges.py`: seven additional tests for empty inputs, duplicates, copies and separate object instances.
- `.github/workflows/test.yml`: runs the tests on GitHub.

`find_duplicates` uses sets, so its elements must be hashable and the result order is unspecified. `ToDo.list_tasks()` returns a shallow copy. `flatten_list_once()` expands lists by one level and leaves other values unchanged.

The tests were run before the implementation existed, then rerun after the functions and class were added. GitHub Actions runs them on pushes and pull requests to `main` or `master`; it can also be started manually.

[Course exercise](https://gitee.com/lundechen/data_engineering_master_2026_fall/blob/master/session-5/practice-pytest-TDD-1.md)
