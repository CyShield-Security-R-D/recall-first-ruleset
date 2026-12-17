# settings fragments for three deployments of the same API project

INSTALLED_APPS = ["django.contrib.auth", "rest_framework", "catalogue"]

# ruleid: vygl.python.django.drf-missing-throttle-config
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": ["rest_framework.authentication.TokenAuthentication"],
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.CursorPagination",
    "PAGE_SIZE": 40,
}

# ruleid: vygl.python.django.drf-missing-throttle-config
REST_FRAMEWORK = {}

# ruleid: vygl.python.django.drf-missing-throttle-config
REST_FRAMEWORK = {'DEFAULT_RENDERER_CLASSES': ['rest_framework.renderers.JSONRenderer']}

# ok: vygl.python.django.drf-missing-throttle-config
REST_FRAMEWORK = {
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticated"],
    "DEFAULT_THROTTLE_CLASSES": [
        "rest_framework.throttling.AnonRateThrottle",
        "rest_framework.throttling.ScopedRateThrottle",
    ],
    "DEFAULT_THROTTLE_RATES": {"anon": "30/minute", "checkout": "5/minute"},
}

# ok: vygl.python.django.drf-missing-throttle-config
REST_FRAMEWORK = {'PAGE_SIZE': 40, 'DEFAULT_THROTTLE_RATES': {'user': '600/hour'}}

# ok: vygl.python.django.drf-missing-throttle-config
GRAPHENE = {"SCHEMA": "catalogue.schema.schema"}
