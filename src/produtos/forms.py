from django import forms

from common.upload import CustomImageField
from .models import Produtos

class ProdutosForm(forms.ModelForm):
    nome = forms.CharField(max_length=50, required=True, label='Nome')
    tipo = forms.CharField(max_length=50, required=True, label='Tipo')
    valor_compra = forms.FloatField(required=True, label='Valor da compra')
    prazo_validade = forms.DateField(required=False, label='Prazo de validade')
    quantidade_disponivel = forms.IntegerField(required=True, label='Quantidade')
    imagem = CustomImageField()
    class Meta:
        model = Produtos
        fields = [ "nome", "tipo", "valor_compra", "prazo_validade", "quantidade_disponivel", "imagem"]
