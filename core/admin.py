from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Post
from django.forms import ModelForm

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ("email", "first_name", "last_name", "role", "is_staff")
    ordering = ("email",)
    search_fields = ("email",)

admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Post)
