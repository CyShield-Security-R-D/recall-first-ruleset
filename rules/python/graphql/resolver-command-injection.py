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
