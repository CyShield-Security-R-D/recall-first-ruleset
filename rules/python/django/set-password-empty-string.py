import django
from django.contrib.auth.models import User
from django.utils.crypto import get_random_string


def wipe_credentials(member_id):
    member = User.objects.get(pk=member_id)
    # ruleid: vygl.python.django.set-password-empty-string
    member.set_password("")
    member.save()


def create_kiosk_login(label):
    kiosk = User.objects.create(username=label)
    # ruleid: vygl.python.django.set-password-empty-string
    kiosk.set_password('')
    kiosk.save()
    return kiosk


def import_legacy_member(row):
    blank = ""
    member = User(username=row["handle"])
    # ruleid: vygl.python.django.set-password-empty-string
    member.set_password(blank)
    member.save()


def disable_login(member_id):
    member = User.objects.get(pk=member_id)
    # ok: vygl.python.django.set-password-empty-string
    member.set_unusable_password()
    member.save()


def issue_temporary_password(member):
    one_time = get_random_string(24)
    # ok: vygl.python.django.set-password-empty-string
    member.set_password(one_time)
    member.save()
    return one_time


def change_password(member, form):
    # ok: vygl.python.django.set-password-empty-string
    member.set_password(form.cleaned_data["new_password"])
    member.save()
