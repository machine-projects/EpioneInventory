from django.contrib import admin
from .models import InventarioAtivo, InventarioInsumo

@admin.register(InventarioAtivo)
class InventarioAtivoAdmin(admin.ModelAdmin):
    pass

@admin.register(InventarioInsumo)
class InventarioInsumoAdmin(admin.ModelAdmin):
    pass

