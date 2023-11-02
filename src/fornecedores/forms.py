from django import forms

from common.upload import CustomImageField
from .models import Fornecedores

class FornecedoresForm(forms.ModelForm):
    endereco = forms.CharField(max_length=200, required=False, label='Endereço')
    email = forms.EmailField(required=False, label='Email')
    imagem = forms.CharField(max_length=200, required=False)
    telefone = forms.CharField(max_length=11, required=False, label='Telefone')
    imagem = CustomImageField()
    class Meta:
        model = Fornecedores
        fields = ['nome', "endereco", "telefone", "email", "imagem"]
