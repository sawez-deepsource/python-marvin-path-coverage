# coding=utf-8
"""Py2-only string-prefix literals (ur, Ur, uR, UR, ur'') that Py 3.14's
stdlib tokenizer now rejects with `tokenize.TokenError`.

marvin_py/__init__.py:parse_source() wraps the tokenize call in try/except
so analysis still proceeds via typed_ast.ast27 even when these prefixes
appear. This file exercises that fallback path. If our wrap regresses,
the analyzer would crash before producing any issues for this file --
caught by the harness as "ZERO issues on a file that should have N".
"""
# These prefixes are syntax errors in Py 3.x, but legal Py 2.
# typed_ast.ast27 accepts them; our tokenizer-fallback eats the TokenError.

a = ur'plain'
b = Ur'capital-U'
c = uR'capital-R'
d = UR'both-caps'
e = ur"double-quoted"
f = ur'''triple-quoted'''
g = ur"""triple-double"""

# bytes/raw combinations valid in Py2:
h = br'bytes-raw'
i = bR'caps-R'
j = Br'caps-B'
k = BR'both-caps'

# Mixed-prefix uses inside an expression (analyzer must walk past these too).
mixed = (ur'one' + ur'two')
