from django import forms
from .models import Transacoes, TipoTransacao, TipoEntrada, TipoSaida, TipoRealocacao, Status
from anexo.models import Anexo
from common.upload import MultipleFileFieldForm

class TransacoesForm(forms.ModelForm):
    anexos = MultipleFileFieldForm(min_num=0, max_num=5)
    class Meta:
        model = Transacoes
        fields = '__all__'  
    def __init__(self, *args, **kwargs):
        super(TransacoesForm, self).__init__(*args, **kwargs)
        
        # Defina os campos ForeignKey como Select
        self.fields['produto_id'].widget = forms.Select()
        self.fields['fornecedor_id'].widget = forms.Select()
        self.fields['tipo_transacao'].widget = forms.Select()
        self.fields['tipo_entrada'].widget = forms.Select()
        self.fields['tipo_saida'].widget = forms.Select()
        self.fields['tipo_realocacao'].widget = forms.Select()
        self.fields['status'].widget = forms.Select()

        # Defina os campos ForeignKey como não obrigatórios
        self.fields['tipo_entrada'].required = False
        self.fields['tipo_saida'].required = False
        self.fields['tipo_realocacao'].required = False
