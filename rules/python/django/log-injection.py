import logging

logger = logging.getLogger(__name__)


def log_login(request):
    user = request.POST.get("username")
    # ruleid: vygl.python.django.log-injection
    logger.info(f"login attempt for {user}")


def log_agent(request):
    ua = request.headers.get("User-Agent")
    # ruleid: vygl.python.django.log-injection
    logger.warning("request from " + ua)


def log_error(request):
    val = request.GET.get("q")
    # ruleid: vygl.python.django.log-injection
    logging.error("bad query: %s" % val)


def log_safe(request):
    user = request.POST.get("username")
    # ok: vygl.python.django.log-injection
    logger.info("login attempt for %s", user)
