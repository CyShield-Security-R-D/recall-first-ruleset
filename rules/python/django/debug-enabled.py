import os

# ruleid: vygl.python.django.debug-enabled
DEBUG = True

# ruleid: vygl.python.django.debug-enabled
DEBUG = 1

# ruleid: vygl.python.django.debug-enabled
DEBUG = os.environ.get("DEBUG", True)

# ok: vygl.python.django.debug-enabled
DEBUG = os.environ.get("DJANGO_DEBUG", "False") == "True"

# ok: vygl.python.django.debug-enabled
DEBUG = False
