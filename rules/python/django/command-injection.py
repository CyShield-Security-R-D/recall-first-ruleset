import os
import shlex
import subprocess
import pty
from django.core.management import call_command


def ping_host(request):
    host = request.GET.get("host")
    # ruleid: vygl.python.django.command-injection
    os.system("ping -c 1 " + host)


def backup(request):
    name = request.POST["name"]
    # ruleid: vygl.python.django.command-injection
    subprocess.run("tar czf " + name + ".tgz data/", shell=True)


def run_string(request):
    cmd = request.GET.get("cmd")
    # ruleid: vygl.python.django.command-injection
    subprocess.run("echo " + cmd)


def check_out(request):
    arg = request.data.get("arg")
    # ruleid: vygl.python.django.command-injection
    subprocess.check_output("cat " + arg)


def getoutput_sink(request):
    raw = request.body
    # ruleid: vygl.python.django.command-injection
    subprocess.getoutput("grep " + raw + " /var/log/app.log")


def exec_sink(request):
    prog = request.GET.get("prog")
    # ruleid: vygl.python.django.command-injection
    os.execv(prog, [prog])


def header_cmd(request):
    ua = request.headers.get("X-Cmd")
    # ruleid: vygl.python.django.command-injection
    os.popen(ua)


def spawn_sink(request):
    prog = request.GET.get("prog")
    # ruleid: vygl.python.django.command-injection
    os.spawnlpe(os.P_WAIT, prog, prog)


def posix_spawn_sink(request):
    prog = request.GET.get("prog")
    # ruleid: vygl.python.django.command-injection
    os.posix_spawn(prog, [prog], os.environ)


def interpreter_list(request):
    payload = request.GET.get("q")
    # ruleid: vygl.python.django.command-injection
    subprocess.run(["bash", "-c", payload])


def call_command_sink(request):
    name = request.GET.get("cmd")
    # ruleid: vygl.python.django.command-injection
    call_command(name)


def ping_safe(request):
    # ok: vygl.python.django.command-injection
    subprocess.run(["ping", "-c", "1", "127.0.0.1"])


def list_safe(request):
    # ok: vygl.python.django.command-injection
    os.system("ls -la")
