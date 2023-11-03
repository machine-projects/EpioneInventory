from django.db import models

from common.upload import CustomImageField

class CategoriaAtivo(models.Model):
    nome = models.CharField(max_length=50, null=False, unique=True)
    class Meta:
        db_table = 'categoria_ativo'
        
class Produtos(models.Model):
    TIPO_CHOICES = (
        ('Insumo', 'Insumo'),
        ('Ativo', 'Ativo'),
    )

    nome = models.CharField(max_length=50, null=False, unique=True)
    tipo = models.CharField(max_length=50, choices=TIPO_CHOICES, null=False)
    media_compra = models.FloatField(null=False, default=0)
    imagem = CustomImageField(null=True)
    categoria_ativo = models.ForeignKey(CategoriaAtivo, on_delete=models.CASCADE, null=True)
    class Meta:
        db_table = 'produtos'

