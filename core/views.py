# from django.shortcuts import render  # for html pages
# from django.http import HttpResponse  # for text
from django.shortcuts import render, redirect
from .models import Message, Image
from .forms import MessageForm, ImageForm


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
