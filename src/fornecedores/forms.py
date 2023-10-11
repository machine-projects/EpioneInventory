from django import forms
from .models import Fornecedores

class FornecedoresForm(forms.ModelForm):
    endereco = forms.CharField(max_length=200, required=False)
    email = forms.EmailField(required=False)
    imagem = forms.CharField(max_length=200, required=False)
    telefone = forms.CharField(max_length=11, required=False)
    imagem = forms.ImageField(required=False)
    class Meta:
        model = Fornecedores
        fields = ['nome', "endereco", "telefone", "email", "imagem"]
