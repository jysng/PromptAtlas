## Input: code_snippet
import json
from typing import List, Dict, Optional

def load_events(path):
    f = open(path)
    events = json.loads(f.read())
    return events

def active_users(events: List[Dict], since=None) -> List:
    users = []
    for e in events:
        if since and e["ts"] < since:
            continue
        if e["type"] == "login":
            if e["user_id"] not in users:
                users.append(e["user_id"])
    return users

def summarize(events, tags=[]):
    counts = {}
    for e in events:
        if counts.has_key(e["type"]):
            counts[e["type"]] += 1
        else:
            counts[e["type"]] = 1
    tags.append("summarized")
    return counts, tags

## Input: target_python_version
Python 3.12

## Output
### 1. `dict.has_key` was removed in Python 3

```python
if counts.has_key(e["type"]):
```
This raises `AttributeError` on any Python 3 version, so `summarize` fails on the first event.

```python
counts[e["type"]] = counts.get(e["type"], 0) + 1
```
Better still, use `collections.Counter` (see the final version).

### 2. Mutable default argument

```python
def summarize(events, tags=[]):
```
The same list is shared across calls, so `"summarized"` is appended again on every call and leaks between callers.

```python
def summarize(events: Iterable[Event], tags: list[str] | None = None) -> tuple[Counter[str], list[str]]:
    tags = [*(tags or []), "summarized"]
```

### 3. File opened without being closed

```python
f = open(path)
events = json.loads(f.read())
```
The file handle is never closed and the encoding depends on the platform, which can corrupt non-ASCII data on Windows.

```python
with open(path, encoding="utf-8") as f:
    return json.load(f)
```

### 4. Quadratic membership check

```python
if e["user_id"] not in users:
    users.append(e["user_id"])
```
`in` on a list is O(n), so the loop is O(n²); with 100,000 logins this does billions of comparisons.

```python
seen: dict[str, None] = {}
seen.setdefault(e["user_id"], None)   # O(1), keeps first-seen order
```

### 5. Truthiness check on `since`

```python
if since and e["ts"] < since:
```
A valid `since` of `0` is treated as "no filter". Compare with `None` explicitly.

```python
if since is not None and e["ts"] < since:
```

### 6. Deprecated typing aliases and vague types

```python
from typing import List, Dict, Optional
def active_users(events: List[Dict], since=None) -> List:
```
Since Python 3.9, built-in generics (`list[...]`, `dict[...]`) replace `typing.List` and `typing.Dict`, and `X | None` replaces `Optional` (3.10+). `List` with no item type gives type checkers nothing to check.

```python
type Event = dict[str, Any]   # 3.12 type alias syntax

def active_users(events: Iterable[Event], since: float | None = None) -> list[str]:
```

### Refactored version

```python
import json
from collections import Counter
from collections.abc import Iterable
from pathlib import Path
from typing import Any

type Event = dict[str, Any]


def load_events(path: str | Path) -> list[Event]:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def active_users(events: Iterable[Event], since: float | None = None) -> list[str]:
    """Return user IDs with a login event at or after `since`, in first-seen order."""
    seen: dict[str, None] = {}
    for e in events:
        if since is not None and e["ts"] < since:
            continue
        if e["type"] == "login":
            seen.setdefault(e["user_id"], None)
    return list(seen)


def summarize(
    events: Iterable[Event], tags: list[str] | None = None
) -> tuple[Counter[str], list[str]]:
    """Count events by type and return them with a new tag list."""
    counts = Counter(e["type"] for e in events)
    return counts, [*(tags or []), "summarized"]
```

**Notes**
- `summarize` now returns a `Counter`, which is a `dict` subclass, so existing callers that index or iterate it keep working.
- It no longer mutates the caller's `tags` list. If any caller relied on that side effect, update it to use the returned list.
- `since` is typed as `float` on the assumption that `ts` is a Unix timestamp; change the type if it is an ISO string or `datetime`.
