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


class ResizeForm(ImageForm):
    width = forms.IntegerField(min_value=1)
    height = forms.IntegerField(min_value=1)
