# coding=utf-8
"""Py2-only STATEMENT forms that astroid 4 (post-rebuilder) handles via
visit_print / visit_exec / visit_repr.

These are syntax errors in Py 3.x but legal Py 2, and our rebuilder
explicitly translates them. If a visitor regresses, these statements
would either crash analysis or get silently dropped (no issues at all).
"""

x = 1
y = 2

# visit_print  -- Py2 `print` is a STATEMENT, not a function call
print x
print x, y
print >> __import__('sys').stderr, "to stderr"  # py2 redirect form

# visit_exec  -- Py2 `exec` statement form
exec "x = 1"
exec "x = 1" in globals()
exec "x = 1" in globals(), locals()

# visit_repr  -- Py2 backtick repr
s = `x`
t = `x + y`
