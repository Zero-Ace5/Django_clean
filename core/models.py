from django.db import models

# Create your models here.


class Message(models.Model):
    text = models.CharField(max_length=200)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text


class Image(models.Model):
    image = models.ImageField(upload_to="uploads/originals/")
    resized = models.ImageField(
        upload_to="uploads/resized/", blank=True, null=True)
    uploaded = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.image.name
