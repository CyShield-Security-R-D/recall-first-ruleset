from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views import View
from django.http import HttpResponse
from django.views.decorators.http import require_GET, require_http_methods, require_safe


# ruleid: vygl.python.django.csrf-exempt
@csrf_exempt
def webhook(request):
    return HttpResponse("ok")


# ruleid: vygl.python.django.csrf-exempt
@method_decorator(csrf_exempt, name="dispatch")
class ApiView(View):
    def post(self, request):
        return HttpResponse("ok")


# ruleid: vygl.python.django.csrf-exempt
CSRF_TRUSTED_ORIGINS = ["*"]


# ok: vygl.python.django.csrf-exempt
def protected_view(request):
    return HttpResponse("ok")


# Safe-method-only views: Django does not run the CSRF check for GET/HEAD/OPTIONS.

# ok: vygl.python.django.csrf-exempt
@csrf_exempt
@require_http_methods(["GET"])
def liveness(request):
    return HttpResponse("ok")


# ok: vygl.python.django.csrf-exempt
@csrf_exempt
@require_GET
def readiness(request):
    return HttpResponse("ok")


# ok: vygl.python.django.csrf-exempt
@require_http_methods(["GET", "HEAD"])
@csrf_exempt
def status(request):
    return HttpResponse("ok")


# ok: vygl.python.django.csrf-exempt
@csrf_exempt
@require_safe
def version(request):
    return HttpResponse("1")


# ruleid: vygl.python.django.csrf-exempt
@csrf_exempt
@require_http_methods(["GET", "POST"])
def callback(request):
    return HttpResponse("ok")
