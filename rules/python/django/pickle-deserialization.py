# ruleid: vygl.python.django.pickle-deserialization
SESSION_SERIALIZER = "django.contrib.sessions.serializers.PickleSerializer"

# ok: vygl.python.django.pickle-deserialization
SESSION_SERIALIZER = "django.contrib.sessions.serializers.JSONSerializer"
