from django.contrib import admin
from .models import Empreendedor, Documento, HistoricoCredito


@admin.register(Empreendedor)
class EmpreendedorAdmin(admin.ModelAdmin):
    list_display = ('nome_razao_social', 'tipo', 'cpf_cnpj', 'email', 'data_cadastro')
    search_fields = ('nome_razao_social', 'cpf_cnpj', 'email')
    list_filter = ('tipo', 'data_cadastro')


@admin.register(Documento)
class DocumentoAdmin(admin.ModelAdmin):
    list_display = ('descricao', 'empreendedor', 'data_upload')
    search_fields = ('descricao', 'empreendedor__nome_razao_social')
    list_filter = ('data_upload',)


@admin.register(HistoricoCredito)
class HistoricoCreditoAdmin(admin.ModelAdmin):
    list_display = ('empreendedor', 'data_analise', 'pontuacao_score')
    search_fields = ('empreendedor__nome_razao_social',)
    list_filter = ('data_analise', 'pontuacao_score')
