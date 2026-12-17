import pathlib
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


def guarded_realpath_prefix(request):
    name = request.GET.get("file")
    # Canonicalise, test against the base directory, leave on failure: the path
    # that reaches the sink is confined to the base directory.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base + os.sep):
        raise ValueError("outside the base directory")
    # ok: vygl.python.django.unrestricted-fileupload-storage
    return FileResponse(open(full, "rb"))


def guarded_resolved_parents(request):
    name = request.GET.get("file")
    base = pathlib.Path("/srv/files")
    target = base / name
    if base not in target.resolve().parents:
        raise ValueError("outside the base directory")
    # ok: vygl.python.django.unrestricted-fileupload-storage
    return FileResponse(open(target, "rb"))


def guarded_is_relative_to(request):
    name = request.GET.get("file")
    base = pathlib.Path("/srv/files")
    target = (base / name).resolve()
    if not target.is_relative_to(base):
        return None
    # ok: vygl.python.django.unrestricted-fileupload-storage
    return FileResponse(open(target, "rb"))


def guarded_resolved_parent_equals(request):
    name = request.GET.get("file")
    base = pathlib.Path("/srv/files")
    target = base / name
    if target.resolve().parent != base.resolve():
        raise ValueError("outside the base directory")
    # ok: vygl.python.django.unrestricted-fileupload-storage
    return FileResponse(open(target, "rb"))


def raw_prefix_is_not_containment(request):
    name = request.GET.get("file")
    # A prefix test on the raw, un-normalised string does not confine the path
    # ("reports/../../etc/passwd" passes it).
    base = "/srv/files"
    full = os.path.join(base, name)
    if not name.startswith("reports"):
        raise ValueError("unexpected name")
    # ruleid: vygl.python.django.unrestricted-fileupload-storage
    return FileResponse(open(full, "rb"))


def check_without_exit_is_not_a_guard(request):
    name = request.GET.get("file")
    base = "/srv/files"
    full = os.path.join(base, name)
    if not os.path.realpath(full).startswith(base):
        print("path escapes the base directory")
    # ruleid: vygl.python.django.unrestricted-fileupload-storage
    return FileResponse(open(full, "rb"))


def lexical_is_relative_to_is_not_a_guard(request):
    name = request.GET.get("file")
    base = pathlib.Path("/srv/files")
    # is_relative_to is lexical: without resolve(), "x/../../etc" still passes.
    target = base / name
    if not target.is_relative_to(base):
        return None
    # ruleid: vygl.python.django.unrestricted-fileupload-storage
    return FileResponse(open(target, "rb"))


def deny_list_is_not_containment(request):
    name = request.GET.get("file")
    # A test that rejects one directory (deny-list) leaves every other location
    # reachable: it is not a containment check.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if full.startswith(base + "/private"):
        raise ValueError("private area")
    # ruleid: vygl.python.django.unrestricted-fileupload-storage
    return FileResponse(open(full, "rb"))


def guarded_positive_branch(request):
    name = request.GET.get("file")
    # The sink sits inside the branch taken only when the canonical path is
    # under the base directory.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if full.startswith(base + os.sep):
        # ok: vygl.python.django.unrestricted-fileupload-storage
        return FileResponse(open(full, "rb"))
    raise ValueError("outside the base directory")


def guarded_realpath_prefix_weakened(request):
    name = request.GET.get("file")
    # Containment test weakened by a second condition: unless STRICT_PATHS is set the
    # traversing path goes through.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base + os.sep) and os.environ.get("STRICT_PATHS"):
        raise ValueError("outside the base directory")
    # ruleid: vygl.python.django.unrestricted-fileupload-storage
    return FileResponse(open(full, "rb"))


def guarded_realpath_prefix_or_empty(request):
    name = request.GET.get("file")
    # A disjunction keeps the guarantee: every path that fails the test still leaves.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if not name or not full.startswith(base + os.sep):
        raise ValueError("outside the base directory")
    # ok: vygl.python.django.unrestricted-fileupload-storage
    return FileResponse(open(full, "rb"))
