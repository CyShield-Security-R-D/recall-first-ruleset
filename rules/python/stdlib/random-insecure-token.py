import random
import secrets
import string
import uuid


def make_reset_token():
    alphabet = string.ascii_letters + string.digits
    # ruleid: vygl.python.stdlib.random-insecure-token
    return "".join(random.choice(alphabet) for _ in range(32))


def make_otp():
    # ruleid: vygl.python.stdlib.random-insecure-token
    return random.randint(100000, 999999)


def make_session_id():
    # ruleid: vygl.python.stdlib.random-insecure-token
    return random.getrandbits(128)


def seeded_token():
    # ruleid: vygl.python.stdlib.random-insecure-token
    random.seed(42)
    # ruleid: vygl.python.stdlib.random-insecure-token
    return random.random()


def instance_token():
    # ruleid: vygl.python.stdlib.random-insecure-token
    return random.Random(1234).getrandbits(64)


def uuid1_session():
    # ruleid: vygl.python.stdlib.random-insecure-token
    return uuid.uuid1()


def uuid3_token(name):
    # ruleid: vygl.python.stdlib.random-insecure-token
    return uuid.uuid3(uuid.NAMESPACE_DNS, name)


def secure_token():
    # ok: vygl.python.stdlib.random-insecure-token
    return secrets.token_hex(32)


def secure_uuid():
    # ok: vygl.python.stdlib.random-insecure-token
    return uuid.uuid4()
