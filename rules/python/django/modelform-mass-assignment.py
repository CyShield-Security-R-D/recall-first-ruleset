from django import forms
from rest_framework import serializers
from .models import User


class UserForm(forms.ModelForm):
    # ruleid: vygl.python.django.modelform-mass-assignment
    class Meta:
        model = User
        fields = "__all__"


class ProfileForm(forms.ModelForm):
    # ruleid: vygl.python.django.modelform-mass-assignment
    class Meta:
        model = User
        exclude = ["password"]


class UserSerializer(serializers.ModelSerializer):
    # ruleid: vygl.python.django.modelform-mass-assignment
    class Meta:
        model = User
        fields = "__all__"


class SafeForm(forms.ModelForm):
    # ok: vygl.python.django.modelform-mass-assignment
    class Meta:
        model = User
        fields = ["name", "email"]
