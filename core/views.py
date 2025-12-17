# from django.shortcuts import render  # for html pages
# from django.http import HttpResponse  # for text
from django.shortcuts import render, redirect
from .models import Message, Image
from .forms import MessageForm, ImageForm, ResizeForm
from PIL import Image as PILImage
from django.core.files.base import ContentFile
from io import BytesIO
import os


def home(request):
    if request.method == "POST":
        form = MessageForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/")
    else:
        form = MessageForm()

    messages = Message.objects.all().order_by("-created")
    return render(request, "home.html", {
        "form": form,
        "messages": messages,
    })

    # messages = Message.objects.all()
    # return render(request, "home.html", {"messages": messages})
    # # return render(request, "home.html")
    # # return HttpResponse("Clean.")


def upload_image(request):
    if request.method == "POST":
        form = ImageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("/upload/")
    else:
        form = ImageForm()

    images = Image.objects.all().order_by("-uploaded")
    return render(request, "upload.html", {
        "form": form,
        "images": images,
    })


def resize_image(request):
    if request.method == "POST":
        form = ResizeForm(request.POST, request.FILES)
        if form.is_valid():
            img_obj = form.save(commit=False)

            width = form.cleaned_data["width"]
            height = form.cleaned_data["height"]

            pil_img = PILImage.open(img_obj.image)
            resized_image = pil_img.resize((width, height))

            buffer = BytesIO()
            img_format = pil_img.format or "PNG"
            resized_image.save(buffer, format=img_format)
            buffer.seek(0)

            filename = os.path.basename(img_obj.image.name)
            img_obj.resized.save(filename, ContentFile(buffer.read()))

            img_obj.save()
            return redirect("/resize/")
    else:
        form = ResizeForm()

    images = Image.objects.filter(resized__isnull=False).order_by("-uploaded")
    return render(request, "resize.html", {
        "form": form,
        "images": images,
    })
