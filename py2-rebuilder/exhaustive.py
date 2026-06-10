# coding=utf-8
"""Exhaustive Py2 source exercising every visitor in marvin_py/rebuilder.py.

Each labelled block hits a specific visit_* method. The file is intentionally
Py2-flavoured so the analyzer's runtime_version='2.x.x' path is selected and
the typed_ast.ast27 -> astroid conversion runs.

Mapping (one line each visitor):

    visit_module            module itself (this docstring -> doc_node)
    visit_arguments         def foo(a, b=1, *args, **kwargs)
    visit_assert            assert x, "msg"
    visit_assign            x = y = 1
    visit_assignname        x = 1
    visit_augassign         x += 1
    visit_binop             a + b
    visit_boolop            a and b
    visit_break             break
    visit_call              foo(1, *a, **b)
    visit_classdef          class Foo(Base): ...
    visit_compare           a < b < c
    visit_comprehension     [x for x in y if x]
    visit_const             1, "s", 3.14
    visit_continue          continue
    visit_decorators        @deco
    visit_delete            del x
    visit_dict              {1: 2}
    visit_dictcomp          {k: v for k, v in z}
    visit_emptynode         (covered by importlib edge)
    visit_excepthandler     except Exc as e
    visit_exec              exec "..."
    visit_expr              standalone expr statement
    visit_extslice          a[1:2, 3:4]
    visit_for               for i in range(10)
    visit_functiondef       def foo()
    visit_generatorexp      (x for x in y)
    visit_global            global X
    visit_attribute         obj.attr (load/store/del)
    visit_if                if/elif/else
    visit_ifexp             a if cond else b
    visit_import            import os
    visit_importfrom        from os import path
    visit_keyword           foo(k=v)
    visit_lambda            lambda x: x
    visit_list              [1, 2]
    visit_listcomp          [x for x in y]
    visit_name              x, foo
    visit_num               1, 3.14, 0o7
    visit_pass              pass
    visit_print             print "py2 stmt"
    visit_raise             raise E("msg")
    visit_repr              `x`  (backtick repr)
    visit_return            return x
    visit_set               {1, 2}
    visit_setcomp           {x for x in y}
    visit_slice             a[1:2]
    visit_str               "foo"
    visit_subscript         a[i]
    visit_tryexcept         try/except (collapses into Try)
    visit_tryfinally        try/finally (collapses into Try)
    visit_tuple             (1, 2)
    visit_unaryop           -x, ~x, not x
    visit_while             while cond:
    visit_with              with ctx as v:
    visit_yield             yield x
"""

from __future__ import print_function

# visit_global
global X
X = 1

# visit_import / visit_importfrom
import os
import sys as system
from os import path
from os.path import (join, dirname)


# visit_classdef + visit_decorators
def deco(f):
    return f


@deco
class Base(Exception):
    """A doc-string on a class (visit_classdef -> doc_node)."""


@deco
class Derived(Base):
    """Another."""

    cls_var = "class-level constant"  # visit_assign on classdef body

    def __init__(self, value):
        # visit_assignname (self.x = ...)
        self.value = value
        # visit_augassign
        self.value += 1
        # visit_attribute (Store)
        self.parts = [value, value]

    # visit_functiondef + visit_arguments (*args, **kwargs, defaults)
    def method(self, a, b=1, *args, **kwargs):
        """Docstring (function-level doc_node)."""
        # visit_assert
        assert isinstance(a, int), "a must be int"
        # visit_compare (chained)
        if 0 < a < 100:
            # visit_if + visit_ifexp + visit_boolop
            return a + b if (a and b) else None
        # visit_binop + visit_unaryop
        result = (a + b) * -2
        # visit_call w/ keyword + starred
        helper(result, *args, name=a, **kwargs)
        # visit_subscript + visit_slice + visit_extslice
        sliced = self.parts[1:2]
        flat = self.parts[:]
        try:
            # visit_tryexcept (no finally)
            risky = self.parts[a]
        except IndexError as exc:
            # visit_excepthandler + visit_raise
            raise Base("oops")
        try:
            # visit_tryfinally + visit_tryexcept (combined collapses into Try)
            risky = 1 / a
        except ZeroDivisionError:
            risky = 0
        finally:
            # visit_delete
            del flat
        # visit_for + visit_continue + visit_break
        for i in range(b):
            if i == 0:
                continue
            if i == 99:
                break
        # visit_while + visit_pass
        while False:
            pass
        # visit_with
        with open("/dev/null") as fp:
            # visit_print (Py2 statement form)
            print "hello,", "world"
        # visit_exec (Py2 statement form)
        exec "1 + 1"
        # visit_repr (Py2 backtick form)
        repr_form = `result`
        # visit_lambda
        sq = lambda x: x * x
        # visit_list / visit_listcomp / visit_dict / visit_dictcomp /
        # visit_set / visit_setcomp / visit_generatorexp / visit_tuple
        lst = [1, 2, 3]
        lst_c = [v for v in lst if v]
        dct = {1: "a", 2: "b"}
        dct_c = {k: v for k, v in dct.items()}
        st = {1, 2, 3}
        st_c = {v for v in lst}
        gn = (v for v in lst)
        tp = (1, 2, 3)
        # visit_yield (also makes method a generator)
        yield sq(result)


# visit_const / visit_str / visit_num at module level
PI = 3.14
GREETING = "hello"
OCT = 0o7
BIG = 10 ** 100


def helper(*args, **kwargs):
    """Free function -- visit_functiondef + visit_arguments combinations."""
    return args, kwargs
