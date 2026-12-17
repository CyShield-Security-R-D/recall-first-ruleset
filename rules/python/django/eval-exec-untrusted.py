import ast
import importlib


def calc(request):
    expr = request.GET.get("expr")
    # ruleid: vygl.python.django.eval-exec-untrusted
    return eval(expr)


def run_code(request):
    src = request.POST["code"]
    # ruleid: vygl.python.django.eval-exec-untrusted
    exec(src)


def dynamic_import(request):
    mod = request.POST.get("mod")
    # ruleid: vygl.python.django.eval-exec-untrusted
    return importlib.import_module(mod)


def compile_code(request):
    src = request.data.get("src")
    # ruleid: vygl.python.django.eval-exec-untrusted
    return compile(src, "<user>", "exec")


def safe_literal(request):
    data = request.GET.get("data")
    # ok: vygl.python.django.eval-exec-untrusted
    return ast.literal_eval(data)
