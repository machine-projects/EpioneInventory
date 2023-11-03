from django import forms

from produtos.models import Produtos
from .models import Transacoes, TipoTransacao, TipoEntrada, TipoSaida, TipoRealocacao, Status
from anexo.models import Anexo


class TransacoesForm(forms.ModelForm):
    produtos = forms.ModelMultipleChoiceField(queryset=Produtos.objects.all(), label="Selecionar Produtos", required=True)
    
    class Meta:
        model = Transacoes
        fields = ['tipo_transacao',
                'tipo_entrada',
                'tipo_saida',
                'tipo_realocacao',
                'status',
                'setor',
                'inventario_insumo',
                'inventario_ativo',
]
    def __init__(self, *args, **kwargs):
        super(TransacoesForm, self).__init__(*args, **kwargs)
        
        # Defina os campos ForeignKey como Select
        self.fields['tipo_transacao'].widget = forms.Select()
        self.fields['tipo_entrada'].widget = forms.Select()
        self.fields['tipo_saida'].widget = forms.Select()
        self.fields['tipo_realocacao'].widget = forms.Select()
        self.fields['status'].widget = forms.Select()
        self.fields['setor'].widget = forms.Select()
        self.fields['inventario_insumo'].widget = forms.Select()
        self.fields['inventario_ativo'].widget = forms.Select()

        # Defina os campos ForeignKey como não obrigatórios
        self.fields['tipo_entrada'].required = False
        self.fields['tipo_saida'].required = False
        self.fields['tipo_realocacao'].required = False
