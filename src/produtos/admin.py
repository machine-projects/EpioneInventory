from django.contrib import admin
# Register your models here.
from .models import Produtos


@admin.register(Produtos)
class ProdutosAdmin(admin.ModelAdmin):
    pass

@admin.register(CategoriaAtivo)
class CategoriaAtivoAdmin(admin.ModelAdmin):
    pass
