from django.db import models
from fornecedores.models import Fornecedores
from produtos.models import Produtos


# Create your models here.
class Transacoes(models.Model):
    TIPO_TRANSACAO_CHOICES = (
        (1, 'Entrada Compra'),
        (2, 'Entrada Doação'),
        (3, 'Saída'),
    )
    STATUSO_CHOICES = (
        (1, 'Aguardando do Confirmação Responsavel'),
        (2, 'Realizada com sucesso!'),
        (3, 'Reprovada pelo Aprovador!'),
        (4, 'Cancelada'),
        (5, 'Rascunho'),
    )

    produto_id = models.ForeignKey(Produtos, null=False, on_delete=models.CASCADE)
    fornecedor_id = models.ForeignKey(Fornecedores, null=False, on_delete=models.CASCADE)
    quantidade = models.IntegerField(null=False)
    valor = models.FloatField(null=False)
    tipo_transacao = models.IntegerField( choices=TIPO_TRANSACAO_CHOICES, null=False)
    status = models.IntegerField( choices=STATUSO_CHOICES, null=False)
    class Meta:
        db_table = 'transacoes'

