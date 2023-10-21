from django.db import models
from fornecedores.models import Fornecedores
from produtos.models import Produtos


from django.db import models

class TransacaoTipo(models.Model):
    nome = models.CharField(max_length=50, unique=True)

class TransacaoTipoEntrada(models.Model):
    nome = models.CharField(max_length=50, unique=True)

class TransacaoTipoSaida(models.Model):
    nome = models.CharField(max_length=50, unique=True)

class TransacaoTipoRealocacao(models.Model):
    nome = models.CharField(max_length=50, unique=True)

class TransacaoStatus(models.Model):
    nome = models.CharField(max_length=50, unique=True)


class Transacoes(models.Model):
    produto_id = models.ForeignKey(Produtos, on_delete=models.CASCADE)
    fornecedor_id = models.ForeignKey(Fornecedores, on_delete=models.CASCADE)
    quantidade = models.IntegerField()
    valor = models.FloatField()
    tipo_transacao = models.ForeignKey(TransacaoTipo, on_delete=models.CASCADE)
    tipo_entrada = models.ForeignKey(TransacaoTipoEntrada, on_delete=models.CASCADE, null=True, blank=True)
    tipo_saida = models.ForeignKey(TransacaoTipoSaida, on_delete=models.CASCADE, null=True, blank=True)
    tipo_realocacao = models.ForeignKey(TransacaoTipoRealocacao, on_delete=models.CASCADE, null=True, blank=True)
    status = models.ForeignKey(TransacaoStatus, on_delete=models.CASCADE)
