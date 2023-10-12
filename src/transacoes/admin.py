from django.contrib import admin
# Register your models here.
from .models import Transacoes

@admin.register(Transacoes)
class TransacoesAdmin(admin.ModelAdmin):
    pass

