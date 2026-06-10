"""Py 3.14: PEP 750 ``t"..."`` template strings, PEP 779 free-threaded markers."""

# PEP 750 -- t-string literals (template-string objects, not formatted strings).
# A t-string returns a string.templatelib.Template object you can pass to a
# template-aware function. Differs from an f-string in that the interpolations
# are NOT eagerly formatted -- the consumer decides how to render each part.

name = "world"
greeting = t"hello, {name}!"

# Combined with conversion + spec, same shape as f-strings.
score = 0.9
formatted = t"score = {score:.2f}"
debug = t"{name=!r}"

# Multiline / mixed with normal strings.
long_text = (
    t"line 1: {name}\n"
    t"line 2: {score}\n"
)

# Iterable view of the template.
for part in greeting:
    pass  # part is a string or an Interpolation
