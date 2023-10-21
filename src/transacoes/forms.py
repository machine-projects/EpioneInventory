from django import forms
from .models import Transacoes

class TransacoesForm(forms.ModelForm):
    nome = forms.CharField(max_length=50, required=True)
    produto_id = forms.ForeignKey(Produtos, on_delete=forms.CASCADE)
    fornecedor_id = forms.ForeignKey(Fornecedores, on_delete=forms.CASCADE)
    quantidade = forms.IntegerField()
    valor = forms.FloatField()
    tipo_transacao = forms.IntegerField(choices=TIPO_TRASACAO_CHOICES)
    tipo_entrada = forms.IntegerField(choices=TIPO_ENTRADA_CHOICES, required=False)
    tipo_saida = forms.IntegerField(choices=TIPO_SAIDA_CHOICES, required=False)
    tipo_realocacao = forms.IntegerField(choices=TIPO_REALOCACAO_CHOICES, required=False)
    status = forms.IntegerField(choices=STATUS_CHOICES)
    class Meta:
        model = Transacoes
        fields = [ "nome", "descricao"]
