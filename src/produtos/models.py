from django.db import models

from common.upload import CustomImageField


# Create your models here.
class Produtos(models.Model):
    TIPO_CHOICES = (
        ('Insumo', 'Insumo'),
        ('Ativo', 'Ativo'),
    )

    nome = models.CharField(max_length=50, null=False, unique=True)
    tipo = models.CharField(max_length=50, choices=TIPO_CHOICES, null=False)
    valor_compra = models.FloatField(null=False)
    prazo_validade = models.DateField(null=True)
    quantidade_disponivel = models.IntegerField(null=False)
    imagem = CustomImageField(null=True)

    class Meta:
        db_table = 'produtos'

