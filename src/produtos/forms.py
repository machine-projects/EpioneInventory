from django import forms

from common.upload import CustomImageField
from .models import Produtos, CategoriaAtivo

class ProdutosForm(forms.ModelForm):

    nome = forms.CharField(max_length=50, required=True, label='Nome')
    tipo = forms.CharField(max_length=50, required=True, label='Tipo')
    media_compra = forms.FloatField(required=False, label='Valor da compra')
    imagem = CustomImageField()
    categoria_ativo = forms.ModelMultipleChoiceField(queryset=CategoriaAtivo.objects.all(), widget=forms.CheckboxSelectMultiple,required=False, label='Categoria do Ativo')
    class Meta:
        model = Produtos
        fields = [ "nome", "tipo", "imagem"]
