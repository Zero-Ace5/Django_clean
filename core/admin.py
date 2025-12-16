from django.contrib import admin
from .models import Message, Image

# Register your models here.

# admin.site.register(Message) Simple admin this + above 2 lines


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ("text", "created")
    search_fields = ("text",)
    ordering = ("-created",)


admin.site.register(Image)
