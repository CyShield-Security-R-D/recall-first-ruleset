from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views import View
from django.http import HttpResponse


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
