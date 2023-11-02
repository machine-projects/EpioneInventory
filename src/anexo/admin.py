from django.contrib import admin
from .models import Anexo


@admin.register(Anexo)
class AnexoAdmin(admin.ModelAdmin):
    pass
