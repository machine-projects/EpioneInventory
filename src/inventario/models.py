from django.db import models
from produtos.models import Produtos
from setores.models import Setores
from fornecedores.models import Fornecedores
from django.contrib.auth.models import User

class InventarioInsumo(models.Model):
    produto = models.ForeignKey(Produtos, on_delete=models.CASCADE)
    setor = models.ForeignKey(Setores, on_delete=models.CASCADE)
    fornecedor = models.ForeignKey(Fornecedores, on_delete=models.CASCADE)
    custo = models.FloatField()
    
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_alteracao = models.DateTimeField(auto_now=True) 
    usuario_criacao = models.ForeignKey(User, on_delete=models.SET_NULL, null=False, blank=False)
    usuario_alteracao = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    class Meta:
        db_table = 'inventario_insumo'


class InventarioAtivo(models.Model):
    produto = models.ForeignKey(Produtos, on_delete=models.CASCADE)
    setor = models.ForeignKey(Setores, on_delete=models.CASCADE)
    fornecedor = models.ForeignKey(Fornecedores, on_delete=models.CASCADE)
    custo = models.FloatField()
    
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_alteracao = models.DateTimeField(auto_now=True) 
    usuario_criacao = models.ForeignKey(User, on_delete=models.SET_NULL, null=False, blank=False)
    usuario_alteracao = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    class Meta:
        db_table = 'inventario_ativo'

