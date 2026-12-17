import hashlib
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


def retry_delay(attempt, ceiling):
    # ok: vygl.python.stdlib.random-insecure-token
    return random.uniform(0.0, ceiling)


def seed_contacts(contact_titles, authors):
    # ok: vygl.python.stdlib.random-insecure-token
    num_contacts = random.randint(2, 3)
    # ok: vygl.python.stdlib.random-insecure-token
    title = random.choice(contact_titles)
    # ok: vygl.python.stdlib.random-insecure-token
    author = random.choice(authors)
    # ok: vygl.python.stdlib.random-insecure-token
    summary = " ".join(random.sample(contact_titles, 2))
    # ok: vygl.python.stdlib.random-insecure-token
    random.shuffle(contact_titles)
    return num_contacts, title, author, summary


def create_user(names, alphabet):
    # ok: vygl.python.stdlib.random-insecure-token
    plain = make_user(name=random.choice(names), password="set-later")
    # ruleid: vygl.python.stdlib.random-insecure-token
    weak = make_user(name="bob", password=random.choice(names))
    # ruleid: vygl.python.stdlib.random-insecure-token
    api_key = random.getrandbits(256)
    # ruleid: vygl.python.stdlib.random-insecure-token
    payload = {"user": "bob", "nonce": random.randint(0, 2**32)}
    # ruleid: vygl.python.stdlib.random-insecure-token
    ident = "".join(random.choices(alphabet, k=24))
    # ruleid: vygl.python.stdlib.random-insecure-token
    digest = hashlib.sha256(str(random.random()).encode()).hexdigest()
    return plain, weak, api_key, payload, ident, digest


def send_login_challenge(user):
    # ruleid: vygl.python.stdlib.random-insecure-token
    code = random.randint(100000, 999999)
    # The six-digit idiom is a one-time code even under a neutral name.
    # ruleid: vygl.python.stdlib.random-insecure-token
    number = random.randrange(10**5, 10**6)
    deliver(user, code, number)


def issue_cookie(resp):
    # ruleid: vygl.python.stdlib.random-insecure-token
    resp.set_cookie("sid", value=str(random.getrandbits(64)))


def simulate_dice_and_latency():
    # ok: vygl.python.stdlib.random-insecure-token
    roll = random.randint(1, 6)
    # ok: vygl.python.stdlib.random-insecure-token
    latency_ms = random.randint(50, 2000)
    return roll, latency_ms


def padded_code():
    # ruleid: vygl.python.stdlib.random-insecure-token
    return str(random.randint(0, 999999)).zfill(6)


def build_string_from_list(n):
    # ruleid: vygl.python.stdlib.random-insecure-token
    chars = [random.choice(string.ascii_letters) for _ in range(n)]
    return "".join(chars)


def accumulate(n):
    password = ""
    for _ in range(n):
        # ruleid: vygl.python.stdlib.random-insecure-token
        password += random.choice(string.ascii_letters)
    return password


def raw_key_material():
    # ruleid: vygl.python.stdlib.random-insecure-token
    key = random.randbytes(32)
    return key


def pick_dictionary_key(items):
    # ok: vygl.python.stdlib.random-insecure-token
    key = random.choice(list(items))
    return items[key]


def shuffled_rows(rows):
    # ok: vygl.python.stdlib.random-insecure-token
    order = [random.random() for _ in rows]
    return sorted(zip(order, rows))


def upload_name():
    # ok: vygl.python.stdlib.random-insecure-token
    return "upload_%d.tmp" % random.randint(0, 9999)


def provision_account(db, name):
    # "..._pass" is a common name for a generated password.
    # ruleid: vygl.python.stdlib.random-insecure-token
    tmp_pass = hex(random.getrandbits(64))
    db.insert(name=name, secret_hash=tmp_pass)
    return tmp_pass


def simulate_exam(results):
    # "pass" as the start of an unrelated word (pass rate, pass count) is not a secret.
    # ok: vygl.python.stdlib.random-insecure-token
    pass_rate = random.random()
    # ok: vygl.python.stdlib.random-insecure-token
    passes = random.randint(0, 10)
    return pass_rate, passes
