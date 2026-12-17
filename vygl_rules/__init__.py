"""vygl-rules: portable runner, knowledge contracts and evaluation tooling.

The rule catalog itself lives in ``rules/`` and needs nothing from this package:
existing users keep scanning with ``opengrep``/``semgrep --config rules``. This
package adds the reviewed pack, its security-knowledge contracts, and the
local tooling that consumes them (see docs/USAGE.md).
"""

__version__ = "0.5.0rc1"
