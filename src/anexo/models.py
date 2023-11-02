from django.db import models

from common.upload import custom_upload_to


class Anexo(models.Model):

    arquivo = models.FileField(upload_to=custom_upload_to)
    instancia = models.CharField(max_length=50)
    id_operacao = models.SmallIntegerField()
    
    class Meta:
        db_table = 'anexo'