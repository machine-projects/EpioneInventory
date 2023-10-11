from django import forms

from common.upload import CustomImageField
from .models import Produtos

class ProdutosForm(forms.ModelForm):
    nome = forms.CharField(max_length=50, required=True)
    tipo = forms.CharField(max_length=50, required=True)
    valor_compra = forms.FloatField(required=True)
    prazo_validade = forms.DateField(required=False)
    quantidade_disponivel = forms.IntegerField(required=True)
    imagem = CustomImageField()
    class Meta:
        model = Produtos
        fields = [ "nome", "tipo", "valor_compra", "prazo_validade", "quantidade_disponivel", "imagem"]
