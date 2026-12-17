import re

# Catastrophic-backtracking regex literals (nested quantifiers) -- ReDoS.


def check(value):
    # ruleid: vygl.python.redos.vulnerable-regex
    re.compile("(a+)+")
    # ruleid: vygl.python.redos.vulnerable-regex
    pat = r"([0-9]+)*#"
    return re.match(pat, value)


def safe(value):
    # ok: vygl.python.redos.vulnerable-regex
    return re.compile("[0-9]+#").match(value)
