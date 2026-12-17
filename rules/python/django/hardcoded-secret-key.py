import os

# ruleid: vygl.python.django.hardcoded-secret-key
SECRET_KEY = "django-insecure-3k8s!a2b9c0d1e2f3g4h5i6j7k8l9m0n1o2p"

# ruleid: vygl.python.django.hardcoded-secret-key
SECRET_KEY = 'single-quoted-hardcoded-secret-value-123'

# ruleid: vygl.python.django.hardcoded-secret-key
SECRET_KEY = os.environ.get("SECRET_KEY", "insecure-default-fallback")

# ok: vygl.python.django.hardcoded-secret-key
SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]
