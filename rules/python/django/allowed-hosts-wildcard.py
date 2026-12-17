import os

# ruleid: vygl.python.django.allowed-hosts-wildcard
ALLOWED_HOSTS = ["*"]

# ruleid: vygl.python.django.allowed-hosts-wildcard
ALLOWED_HOSTS = [".example.com", "*"]

# ruleid: vygl.python.django.allowed-hosts-wildcard
ALLOWED_HOSTS += ["*"]

# ruleid: vygl.python.django.allowed-hosts-wildcard
ALLOWED_HOSTS = os.environ.get("HOSTS", "*").split(",")

# ok: vygl.python.django.allowed-hosts-wildcard
ALLOWED_HOSTS = ["app.example.com", "www.example.com"]
