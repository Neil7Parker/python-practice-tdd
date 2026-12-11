"""Small Python collection, function and object-oriented exercises."""


def find_duplicates(lst):
    """Return each repeated hashable value once; result order is unspecified."""
    seen = set()
    duplicates = set()
    for value in lst:
        if value in seen:
            duplicates.add(value)
        else:
            seen.add(value)
    return list(duplicates)


def difference_set(a, b):
    """Return values in a but not b without modifying either input."""
    return a - b


def square_tuple(tpl):
    """Return a new tuple containing the square of each input number."""
    return tuple(value ** 2 for value in tpl)


def merge_dicts(d1, d2):
    """Merge numeric dictionaries, adding values when a key is shared."""
    merged = d1.copy()
    for key, value in d2.items():
        if key in merged:
            merged[key] += value
        else:
            merged[key] = value
    return merged


class ToDo:
    """Manage a separate ordered list of tasks for each instance."""

    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        """Append a task; repeated task strings are allowed."""
        self.tasks.append(task)

    def remove_task(self, task):
        """Remove the first matching task, or do nothing if absent."""
        if task in self.tasks:
            self.tasks.remove(task)

    def list_tasks(self):
        """Return a shallow copy, protecting the internal list structure."""
        return self.tasks.copy()


def flatten_list_once(lst):
    """Flatten nested lists by one level, retaining other objects as values."""
    flattened = []
    for value in lst:
        if isinstance(value, list):
            flattened.extend(value)
        else:
            flattened.append(value)
    return flattened
