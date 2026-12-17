import pickle
import json
import jsonpickle


def load_state(request):
    blob = request.body
    # ruleid: vygl.python.django.pickle-loads-untrusted
    return pickle.loads(blob)


def load_cookie(request):
    data = request.COOKIES.get("data")
    # ruleid: vygl.python.django.pickle-loads-untrusted
    return pickle.loads(data.encode())


def load_upload(request):
    f = request.FILES["state"]
    # ruleid: vygl.python.django.pickle-loads-untrusted
    return pickle.load(f)


def load_jsonpickle(request):
    payload = request.POST.get("obj")
    # ruleid: vygl.python.django.pickle-loads-untrusted
    return jsonpickle.decode(payload)


def load_safe(request):
    blob = request.body
    # ok: vygl.python.django.pickle-loads-untrusted
    return json.loads(blob)
