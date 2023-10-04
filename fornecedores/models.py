from django.db import models


# Create your models here.
class Fornecedores(models.Model):
    nome = models.CharField(max_length=50, null=False, unique=True)
    endereco = models.CharField(max_length=200)
    telefone = models.CharField(max_length=11)
    email = models.CharField(max_length=50)
    class Meta:
        db_table = 'fornecedores'

