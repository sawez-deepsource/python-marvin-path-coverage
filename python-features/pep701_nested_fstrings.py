"""PEP 701 (3.12+): unrestricted f-string contents.

Pre-3.12 disallowed reusing quote chars inside an f-string and limited backslashes /
multi-line interpolations. PEP 701 lifted those restrictions.
"""

items = ["alpha", "beta", "gamma"]
mapping = {"key": "value", "next": "thing"}

# Nested f-strings with same quote char.
nested = f"outer {f"inner {items[0]}"} done"

# Backslashes inside an interpolation (was a SyntaxError before 3.12).
escaped = f"escaped: {'\n'.join(items)}"

# Multi-line expression inside braces.
multiline = f"sum is {
    sum(
        len(s)
        for s in items
    )
}"

# Quote reuse (formerly required swapping quote style).
m = f"got {mapping["key"]} and {mapping["next"]}"
