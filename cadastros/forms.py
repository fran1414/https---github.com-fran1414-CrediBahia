from django import forms
from .models import Empreendedor, Documento, HistoricoCredito


class EmpreendedorForm(forms.ModelForm):
    class Meta:
        model = Empreendedor
        fields = ['tipo', 'nome_razao_social', 'cpf_cnpj', 'email', 'telefone', 'renda_mensal', 'endereco']


class DocumentoForm(forms.ModelForm):
    class Meta:
        model = Documento
        fields = ['empreendedor', 'descricao', 'arquivo']


class HistoricoCreditoForm(forms.ModelForm):
    class Meta:
        model = HistoricoCredito
        fields = ['empreendedor', 'data_analise', 'pontuacao_score', 'observacoes']
