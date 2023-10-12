from django.db import models

from common.upload import CustomImageField


# Create your models here.
class Fornecedores(models.Model):
    nome = models.CharField(max_length=50, null=False, unique=True)
    endereco = models.CharField(max_length=200, null=True)
    telefone = models.CharField(max_length=11, null=True)
    email = models.CharField(max_length=50, null=True)
    imagem = CustomImageField(null=True)
    class Meta:
        db_table = 'fornecedores'

