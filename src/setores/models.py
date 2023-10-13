from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Setores(models.Model):
    nome = models.CharField(max_length=50, unique=True, db_index=True)
    descricao = models.CharField(max_length=200)
    class Meta:
        db_table = 'setores'

class SetorUser(models.Model):
    user_id = models.ForeignKey(User, verbose_name="Usuario", on_delete=models.CASCADE)
    setor_id = models.ForeignKey(Setores, verbose_name="Setor", on_delete=models.CASCADE)
    responsavel = models.BooleanField(default=False, verbose_name="Responsavel")
    class Meta:
        db_table = 'setor_user'