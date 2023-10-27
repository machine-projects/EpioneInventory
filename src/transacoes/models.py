from django.db import models
from fornecedores.models import Fornecedores
from produtos.models import Produtos
from inventario.models import InventarioAtivo, InventarioInsumo

from django.db import models

class TipoTransacao(models.Model):
    nome = models.CharField(max_length=50, unique=True)

class TipoEntrada(models.Model):
    nome = models.CharField(max_length=50, unique=True)

class TipoSaida(models.Model):
    nome = models.CharField(max_length=50, unique=True)

class TipoRealocacao(models.Model):
    nome = models.CharField(max_length=50, unique=True)

class Status(models.Model):
    nome = models.CharField(max_length=50, unique=True)

class Transacoes(models.Model):
    produto_id = models.ForeignKey(Produtos, on_delete=models.CASCADE)
    fornecedor_id = models.ForeignKey(Fornecedores, on_delete=models.CASCADE)
    quantidade = models.IntegerField()
    valor = models.FloatField()
    tipo_transacao = models.ForeignKey(TipoTransacao, on_delete=models.CASCADE)
    tipo_entrada = models.ForeignKey(TipoEntrada, on_delete=models.CASCADE, null=True, blank=True)
    tipo_saida = models.ForeignKey(TipoSaida, on_delete=models.CASCADE, null=True, blank=True)
    tipo_realocacao = models.ForeignKey(TipoRealocacao, on_delete=models.CASCADE, null=True, blank=True)
    status = models.ForeignKey(Status, on_delete=models.CASCADE)
    class Meta:
        db_table = 'transacoes'

class TransacaoInventarioInsumo(models.Model):
    trasacao = models.ForeignKey(Transacoes, on_delete=models.CASCADE)
    inventario = models.ForeignKey(InventarioInsumo, on_delete=models.CASCADE)
    class Meta:
        db_table = 'transacoes_inventario_insumo'

class TransacaoInventarioAtivo(models.Model):
    trasacao = models.ForeignKey(Transacoes, on_delete=models.CASCADE)
    inventario = models.ForeignKey(InventarioAtivo, on_delete=models.CASCADE)
    class Meta:
        db_table = 'transacoes_inventario_ativo'