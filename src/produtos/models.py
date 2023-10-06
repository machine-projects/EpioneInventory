from django.db import models


# Create your models here.
class Produtos(models.Model):
    TIPO_CHOICES = (
        ('Insumo', 'Insumo'),
        ('Ativo', 'Ativo'),
    )

    nome = models.CharField(max_length=50, null=False, unique=True)
    tipo = models.CharField(max_length=50, choices=TIPO_CHOICES, null=False)
    valor_compra = models.FloatField(null=False)
    prazo_validade = models.DateField()
    quantidade_disponivel = models.IntegerField(null=False)

    class Meta:
        db_table = 'produtos'

