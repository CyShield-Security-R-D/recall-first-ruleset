import os
import shutil
from pathlib import Path
from django.http import FileResponse
from django.core.files.storage import default_storage
from django.utils.text import get_valid_filename


def download(request):
    fname = request.GET.get("file")
    # ruleid: vygl.python.django.unrestricted-fileupload-storage
    return FileResponse(open("/var/data/" + fname, "rb"))


def read_doc(request):
    doc = request.GET["doc"]
    # ruleid: vygl.python.django.unrestricted-fileupload-storage
    with open(os.path.join("/srv/docs", doc)) as f:
        return f.read()


def upload_save(request):
    upload = request.FILES["doc"]
    name = upload.name
    # ruleid: vygl.python.django.unrestricted-fileupload-storage
    default_storage.save("/srv/uploads/" + name, upload)


def upload_open(request):
    upload = request.FILES.get("doc")
    # ruleid: vygl.python.django.unrestricted-fileupload-storage
    with open(os.path.join("/srv/uploads", upload.name), "wb") as f:
        shutil.copyfileobj(upload, f)


def storage_open(request):
    name = request.GET.get("name")
    # ruleid: vygl.python.django.unrestricted-fileupload-storage
    return default_storage.open(name).read()


def remove_doc(request):
    name = request.POST.get("file")
    # ruleid: vygl.python.django.unrestricted-fileupload-storage
    os.remove(os.path.join("/srv/docs", name))


def write_doc(request):
    name = request.GET["file"]
    # ruleid: vygl.python.django.unrestricted-fileupload-storage
    Path(os.path.join("/srv/docs", name)).write_bytes(b"x")


def cookie_doc(request):
    name = request.COOKIES.get("last")
    # ruleid: vygl.python.django.unrestricted-fileupload-storage
    return Path(name).read_text()


def download_safe(request):
    fname = request.GET.get("file")
    safe = os.path.basename(fname)
    # ok: vygl.python.django.unrestricted-fileupload-storage
    return FileResponse(open(os.path.join("/var/data", safe), "rb"))


def upload_safe(request):
    upload = request.FILES["doc"]
    safe = get_valid_filename(upload.name)
    # ok: vygl.python.django.unrestricted-fileupload-storage
    default_storage.save(os.path.join("/srv/uploads", safe), upload)


def serve_model_file(request):
    # `record` is an ORM instance, not an uploaded file. The old rule sourced
    # `$UPLOAD.name` (i.e. `.name` on ANY object), flagging this benign read;
    # it is now covered only via request.FILES taint propagation.
    record = MyModel.objects.first()
    # ok: vygl.python.django.unrestricted-fileupload-storage
    return FileResponse(open(record.name, "rb"))
