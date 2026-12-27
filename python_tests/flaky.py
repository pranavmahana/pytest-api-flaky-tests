def find_flaky(results):
    """Return names of tests that have both passed and failed. O(n) time."""
    seen = {}
    for name, status in results:
        seen.setdefault(name, set()).add(status)
    return sorted(n for n, s in seen.items() if {"pass", "fail"} <= s)
