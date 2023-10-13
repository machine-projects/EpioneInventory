from django import forms
from .models import Setores

class SetoresForm(forms.ModelForm):
    nome = forms.CharField(max_length=50, required=True)
    descricao = forms.CharField(max_length=200, required=False)
    class Meta:
        model = Setores
        fields = [ "nome", "descricao"]
