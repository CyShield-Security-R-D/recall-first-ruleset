import os
import subprocess

import graphene
import strawberry


class Query:
    def resolve_ping(self, info, host):
        # ruleid: vygl.python.graphql.resolver-command-injection
        os.system("ping -c1 " + host)


class RunJob(graphene.Mutation):
    def mutate(self, info, name):
        # ruleid: vygl.python.graphql.resolver-command-injection
        subprocess.Popen(name, shell=True)


def resolve_logs(obj, info, path):
    # ruleid: vygl.python.graphql.resolver-command-injection
    os.popen("tail " + path)


def resolve_report(obj, info):
    fmt = info.variable_values["format"]
    # ruleid: vygl.python.graphql.resolver-command-injection
    subprocess.call("generate --fmt " + fmt, shell=True)


@strawberry.type
class StrawQuery:
    @strawberry.mutation
    def archive(self, target: str) -> str:
        # ruleid: vygl.python.graphql.resolver-command-injection
        subprocess.run("tar czf out.tgz " + target, shell=True)
        return "ok"


def resolve_exec(obj, info, prog):
    # ruleid: vygl.python.graphql.resolver-command-injection
    os.execvp(prog, [prog])


def resolve_spawn(obj, info, prog):
    # ruleid: vygl.python.graphql.resolver-command-injection
    os.spawnlp(os.P_WAIT, prog, prog)


def resolve_getoutput(obj, info, arg):
    # ruleid: vygl.python.graphql.resolver-command-injection
    return subprocess.getoutput("ls " + arg)


class SafeQuery:
    def resolve_ping(self, info, host):
        # ok: vygl.python.graphql.resolver-command-injection
        subprocess.run(["ping", "-c1", "127.0.0.1"], shell=False)

    def resolve_static(self, info):
        # ok: vygl.python.graphql.resolver-command-injection
        os.system("uptime")


def run_defaults(**kwargs):
    # Plain helper, NOT a GraphQL resolver (no info parameter); anchored kwargs
    # sourcing means this out-of-scope call is not flagged by THIS rule.
    target = kwargs.get("dir")
    # ok: vygl.python.graphql.resolver-command-injection
    os.system("ls " + target)


class ToolQuery:
    def resolve_generate(self, info, name):
        # An argv list with a fixed program and no shell: the value is one argument.
        # ok: vygl.python.graphql.resolver-command-injection
        subprocess.Popen(["tool", "generate", name])

    def resolve_program(self, info, program):
        # ruleid: vygl.python.graphql.resolver-command-injection
        subprocess.run([program, "--version"])
        # ruleid: vygl.python.graphql.resolver-command-injection
        subprocess.run(["sh", "-c", program])

    def resolve_script(self, info, script):
        argv = ["bash", "-c", script]
        # The list variable starts with a fixed program, but that program is a shell.
        # ruleid: vygl.python.graphql.resolver-command-injection
        subprocess.run(argv)
        fixed = ["tool", "generate", script]
        # ok: vygl.python.graphql.resolver-command-injection
        subprocess.run(fixed)

    def resolve_program_list(self, info, program):
        argv = [program, "--version"]
        # ruleid: vygl.python.graphql.resolver-command-injection
        subprocess.run(argv)


class WrappedShellQuery:
    def resolve_wrapped(self, info, script):
        # A shell behind a wrapper program still interprets the value.
        # ruleid: vygl.python.graphql.resolver-command-injection
        subprocess.run(["sudo", "bash", "-c", script])
        # Clustered short options ending in c (-ec, -xc, -euc) are still "run this string".
        # ruleid: vygl.python.graphql.resolver-command-injection
        subprocess.run(["bash", "-euc", script])
        # The same cluster on a program that is not an interpreter is an ordinary argument.
        # ok: vygl.python.graphql.resolver-command-injection
        subprocess.run(["grep", "-rc", script, "/srv/logs"])
        # A remote shell runs its trailing arguments as a command line.
        # ruleid: vygl.python.graphql.resolver-command-injection
        subprocess.run(["ssh", "build-host", script])
        argv = ["docker", "exec", "worker"]
        argv += ["sh", "-c", script]
        # The list starts with a fixed program but is extended with a shell command.
        # ruleid: vygl.python.graphql.resolver-command-injection
        subprocess.run(argv)
        # A wrapper handed the program to run.
        # ruleid: vygl.python.graphql.resolver-command-injection
        subprocess.run(["timeout", script, "--version"])
        # ok: vygl.python.graphql.resolver-command-injection
        subprocess.run(["sudo", "systemctl", "restart", script])
        # The wrapper's own options (-u www, a duration, VAR=value) precede the program.
        # ruleid: vygl.python.graphql.resolver-command-injection
        subprocess.run(["sudo", "-u", "www", script])
        # ruleid: vygl.python.graphql.resolver-command-injection
        subprocess.run(["timeout", "30", script, "--check"])
        # ruleid: vygl.python.graphql.resolver-command-injection
        subprocess.run(["env", "LC_ALL=C", script])
        # The program is appended to a list that so far holds only the wrapper and its options.
        wrapped = ["nice", "-n", "5"]
        wrapped.append(script)
        # ruleid: vygl.python.graphql.resolver-command-injection
        subprocess.run(wrapped)
        # A fixed program after the wrapper options keeps the value a plain argument.
        # ok: vygl.python.graphql.resolver-command-injection
        subprocess.run(["sudo", "-u", "www", "ls", script])
        fixed_wrapped = ["sudo", "systemctl", "status"]
        fixed_wrapped.append(script)
        # ok: vygl.python.graphql.resolver-command-injection
        subprocess.run(fixed_wrapped)
