import yaml


def load_config(request):
    blob = request.body
    # ruleid: vygl.python.django.yaml-load-untrusted
    return yaml.load(blob)


def load_full(request):
    data = request.POST.get("yaml")
    # ruleid: vygl.python.django.yaml-load-untrusted
    return yaml.load(data, Loader=yaml.FullLoader)


def load_unsafe(request):
    data = request.data.get("doc")
    # ruleid: vygl.python.django.yaml-load-untrusted
    return yaml.unsafe_load(data)


def load_upload(request):
    f = request.FILES["spec"]
    # ruleid: vygl.python.django.yaml-load-untrusted
    return yaml.load_all(f.read())


def load_safe(request):
    blob = request.body
    # ok: vygl.python.django.yaml-load-untrusted
    return yaml.safe_load(blob)


def load_safeloader(request):
    data = request.POST.get("yaml")
    # ok: vygl.python.django.yaml-load-untrusted
    return yaml.load(data, Loader=yaml.SafeLoader)
