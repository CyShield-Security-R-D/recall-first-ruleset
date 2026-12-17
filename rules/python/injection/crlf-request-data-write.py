import re

from django.http import JsonResponse

AUDIT_TRAIL = "/var/log/storefront/audit.log"


def record_coupon_use(request):
    coupon = request.POST.get("coupon")
    with open(AUDIT_TRAIL, "a") as trail:
        # ruleid: vygl.python.injection.crlf-request-data-write
        trail.write("coupon redeemed: " + coupon + "\n")
    return JsonResponse({"recorded": True})


def record_client(request):
    agent = request.META.get("HTTP_USER_AGENT")
    entry = f"client={agent}\n"
    trail = open(AUDIT_TRAIL, "a")
    # ruleid: vygl.python.injection.crlf-request-data-write
    trail.write(entry)
    trail.close()
    return JsonResponse({"recorded": True})


def record_search(request):
    phrase = request.GET["phrase"].replace("\r", " ").replace("\n", " ")
    with open(AUDIT_TRAIL, "a") as trail:
        # ok: vygl.python.injection.crlf-request-data-write
        trail.write("search: " + phrase + "\n")
    return JsonResponse({"recorded": True})


def record_referrer(request):
    referrer = re.sub(r"[\r\n]+", "", request.headers.get("Referer"))
    with open(AUDIT_TRAIL, "a") as trail:
        # ok: vygl.python.injection.crlf-request-data-write
        trail.write(referrer)
        # ok: vygl.python.injection.crlf-request-data-write
        trail.write("-- end of entry --\n")
    return JsonResponse({"recorded": True})
