from django.contrib import admin
# Register your models here.
from .models import Setores, SetorUser


@admin.register(Setores)
class SetoresAdmin(admin.ModelAdmin):
    pass

@admin.register(SetorUser)
class SetorUserAdmi(admin.ModelAdmin):
    pass
