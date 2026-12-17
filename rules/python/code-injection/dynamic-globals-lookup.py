def cmd_backup(target):
    return "backup:" + target


def cmd_prune(target):
    return "prune:" + target


def run_cli_command(argv):
    verb = argv[1]
    # ruleid: vygl.python.code-injection.dynamic-globals-lookup
    command = globals()[verb]
    return command(argv[2])


def resolve_plugin(plugin_name, fallback=None):
    # ruleid: vygl.python.code-injection.dynamic-globals-lookup
    return globals().get(plugin_name, fallback)


def pick_local(choice):
    alpha, beta = 1, 2
    # ruleid: vygl.python.code-injection.dynamic-globals-lookup
    return locals()[choice]


def from_function_namespace(callback, symbol):
    # ruleid: vygl.python.code-injection.dynamic-globals-lookup
    hook = callback.__globals__.get(symbol)
    # ruleid: vygl.python.code-injection.dynamic-globals-lookup
    other = vars().get(symbol, None)
    return hook or other


ALLOWED_COMMANDS = {"backup": cmd_backup, "prune": cmd_prune}


def run_cli_command_safely(argv):
    # ok: vygl.python.code-injection.dynamic-globals-lookup
    command = ALLOWED_COMMANDS.get(argv[1])
    if command is None:
        raise SystemExit("unsupported command")
    return command(argv[2])


def fixed_lookups(callback):
    # ok: vygl.python.code-injection.dynamic-globals-lookup
    first = globals()["cmd_backup"]
    # ok: vygl.python.code-injection.dynamic-globals-lookup
    second = callback.__globals__.get("cmd_prune")
    return first, second


def prefixed_lookup(verb):
    # ok: vygl.python.code-injection.dynamic-globals-lookup
    return globals()["cmd_" + verb]
