from django.contrib import admin
# Register your models here.
from django.contrib.auth.models import  Permission


@admin.register(Permission)
class PermissoesAdmin(admin.ModelAdmin):
    pass
