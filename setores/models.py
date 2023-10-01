from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Setores(models.Model):
    nome = models.CharField(max_length=50)
    descricao = models.CharField(max_length=200)

class SetorUser(models.Model):
    user_id = models.ManyToManyField(User, verbose_name="Usuario")
    setor_id = models.ManyToManyField(Setores, verbose_name="Setor")
    responsavel = models.BooleanField(default=False, verbose_name="Responsavel")
