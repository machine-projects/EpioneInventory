from django.contrib import admin
from .models import Transacoes
from .models import TipoTransacao
from .models import TipoEntrada
from .models import TipoSaida
from .models import TipoRealocacao
from .models import Status

@admin.register(Transacoes)
class TransacoesAdmin(admin.ModelAdmin):
    pass

@admin.register(TipoTransacao)
class TipoTransacaoAdmin(admin.ModelAdmin):
    pass

@admin.register(TipoEntrada)
class TipoEntradaAdmin(admin.ModelAdmin):
    pass

@admin.register(TipoSaida)
class TipoSaidaAdmin(admin.ModelAdmin):
    pass

@admin.register(TipoRealocacao)
class TipoRealocacaoAdmin(admin.ModelAdmin):
    pass

@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    pass
