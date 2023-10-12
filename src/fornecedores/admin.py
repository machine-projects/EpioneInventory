from django.contrib import admin
# Register your models here.
from .models import Fornecedores


@admin.register(Fornecedores)
class FornecedoresAdmin(admin.ModelAdmin):
    pass
