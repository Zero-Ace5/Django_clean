from django import forms
from .models import Message, Image


class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ["text"]


class ImageForm(forms.ModelForm):
    class Meta:
        model = Image
        fields = ["image"]
