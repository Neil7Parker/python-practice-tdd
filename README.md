# Python Practice with PyTest and TDD

Six exercises implement collection operations, functions and a small object-oriented task manager. The project follows the instructor's first PyTest/TDD practice and keeps the six supplied tests in `tests/test_all.py`.

## Run

Use Python 3.12 from this repository directory:

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

## Structure and behavior

| API | Approach | Contract |
| --- | --- | --- |
| `find_duplicates(lst)` | Track seen and repeated values using sets | Hashable elements; each duplicate returned once; order unspecified |
| `difference_set(a, b)` | Set subtraction | Directional difference; inputs unchanged |
| `square_tuple(tpl)` | Tuple construction from squared values | New tuple, original order |
| `merge_dicts(d1, d2)` | Copy the first dictionary and merge the second | Numeric values with shared keys summed; inputs unchanged |
| `ToDo` | Per-instance task list | Append tasks, remove the first matching task if present, return a shallow list copy |
| `flatten_list_once(lst)` | Extend nested lists; append other values | Exactly one list level is removed; tuples remain values |

The module implements behavior, tests specify observable requirements, and the workflow recreates the test environment on GitHub. Instance attributes prevent one ToDo object's tasks from leaking into another. Returning a list copy protects the internal list structure; it is not a deep copy of mutable task objects.

## TDD and test coverage

The six supplied tests were written first. Running them before `python_exercises.py` existed produced the expected `ModuleNotFoundError` (Red). Implementing the functions and class made them pass (Green). Seven additional tests check empty input, repeated values, input preservation, task-list isolation and shallow flattening. These thirteen tests verify the stated examples and boundaries; passing tests do not prove correctness for every possible input.

Raw local Red/Green evidence is retained in the course verification directory outside this repository, avoiding publication of local machine paths.

## Pipeline

A push or pull request targeting `main` or `master` triggers `.github/workflows/test.yml`: check out source, set up Python 3.12, install `pytest`, and run `python -m pytest -v`. A manual run is also supported. GitHub Actions reports success only when the test command exits successfully. This is continuous integration for tests; this project does not deploy an application.
