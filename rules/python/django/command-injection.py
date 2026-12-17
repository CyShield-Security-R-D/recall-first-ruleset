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


def generate_project(request):
    project_name = request.POST.get("name")
    # An argv list with a fixed program and no shell: the value is one argument.
    # ok: vygl.python.django.command-injection
    subprocess.Popen(["tool", "generate", project_name])
    cmd = ["tool", "generate", project_name]
    # ok: vygl.python.django.command-injection
    subprocess.run(cmd)


def run_chosen_program(request):
    program = request.GET.get("program")
    # ruleid: vygl.python.django.command-injection
    subprocess.run([program, "--version"])


def run_program_from_list_variable(request):
    program = request.GET.get("program")
    argv = [program, "--version"]
    # The program itself (first element of the list) comes from the request.
    # ruleid: vygl.python.django.command-injection
    subprocess.run(argv)


def run_interpreter_with_command_string(request):
    script = request.POST.get("script")
    # A fixed program that is a shell given -c still interprets the value.
    # ruleid: vygl.python.django.command-injection
    subprocess.run(["sh", "-c", script])
    # ruleid: vygl.python.django.command-injection
    subprocess.run("convert " + script, shell=True)


def run_interpreter_list_variable(request):
    script = request.POST.get("script")
    argv = ["bash", "-c", script]
    # The list variable starts with a fixed program, but that program is a shell.
    # ruleid: vygl.python.django.command-injection
    subprocess.run(argv)


def run_wrapped_shell(request):
    script = request.POST.get("script")
    # A shell behind a wrapper program still interprets the value.
    # ruleid: vygl.python.django.command-injection
    subprocess.run(["sudo", "bash", "-c", script])
    # Clustered short options ending in c (-ec, -xc, -euc) are still "run this string".
    # ruleid: vygl.python.django.command-injection
    subprocess.run(["bash", "-euc", script])
    # The same cluster on a program that is not an interpreter is an ordinary argument.
    # ok: vygl.python.django.command-injection
    subprocess.run(["grep", "-rc", script, "/srv/logs"])
    # A remote shell runs its trailing arguments as a command line.
    # ruleid: vygl.python.django.command-injection
    subprocess.run(["ssh", "build-host", script])
    argv = ["docker", "exec", "worker"]
    argv += ["sh", "-c", script]
    # The list starts with a fixed program but is extended with a shell command.
    # ruleid: vygl.python.django.command-injection
    subprocess.run(argv)
    # A wrapper handed the program to run.
    # ruleid: vygl.python.django.command-injection
    subprocess.run(["timeout", script, "--version"])
    # ok: vygl.python.django.command-injection
    subprocess.run(["sudo", "systemctl", "restart", script])
    # The wrapper's own options (-u www, a duration, VAR=value) precede the program.
    # ruleid: vygl.python.django.command-injection
    subprocess.run(["sudo", "-u", "www", script])
    # ruleid: vygl.python.django.command-injection
    subprocess.run(["timeout", "30", script, "--check"])
    # ruleid: vygl.python.django.command-injection
    subprocess.run(["env", "LC_ALL=C", script])
    # The program is appended to a list that so far holds only the wrapper and its options.
    wrapped = ["nice", "-n", "5"]
    wrapped.append(script)
    # ruleid: vygl.python.django.command-injection
    subprocess.run(wrapped)
    # A fixed program after the wrapper options keeps the value a plain argument.
    # ok: vygl.python.django.command-injection
    subprocess.run(["sudo", "-u", "www", "ls", script])
    fixed_wrapped = ["sudo", "systemctl", "status"]
    fixed_wrapped.append(script)
    # ok: vygl.python.django.command-injection
    subprocess.run(fixed_wrapped)
