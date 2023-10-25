from django.db import models

from common.upload import CustomFileField

class Anexo(models.Model):

    anexo = CustomFileField()
    instacia = models.CharField(max_length=50)
    id_operacao = models.SmallIntegerField()
    
    class Meta:
        db_table = 'anexo'