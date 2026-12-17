from django import forms
from django.contrib.auth import get_user_model

Account = get_user_model()


# ruleid: vygl.python.django.password-default-empty-or-none
def provision_account(email, password=""):
    account = Account(email=email, username=email)
    account.set_password(password)
    account.save()
    return account


# ruleid: vygl.python.django.password-default-empty-or-none
def rotate_credentials(account, new_passwd=None, notify=True):
    account.set_password(new_passwd)
    account.save(update_fields=["password"])


def signup_api(request):
    account = Account(username=request.POST["login"])
    # ruleid: vygl.python.django.password-default-empty-or-none
    account.set_password(request.POST.get("password", ""))
    account.save()


def signup_json(payload):
    account = Account(username=payload["login"])
    # ruleid: vygl.python.django.password-default-empty-or-none
    account.set_password(payload.get("password", None))
    account.save()


# ok: vygl.python.django.password-default-empty-or-none
def provision_checked(email, password):
    if not password:
        raise forms.ValidationError("a password is required")
    account = Account(email=email, username=email)
    account.set_password(password)
    account.save()
    return account


# ok: vygl.python.django.password-default-empty-or-none
def provision_service_account(name, password=None):
    account = Account(username=name)
    account.set_unusable_password()
    account.save()
    return account


def signup_strict(request):
    account = Account(username=request.POST["login"])
    # ok: vygl.python.django.password-default-empty-or-none
    account.set_password(request.POST["password"])
    account.save()
