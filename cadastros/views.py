from django.shortcuts import render, redirect, get_object_or_404
from .models import Empreendedor, Documento, HistoricoCredito
from .forms import EmpreendedorForm, DocumentoForm, HistoricoCreditoForm


# ============== VIEWS DE EMPREENDEDOR ==============

def list(request):
    empreendedores = Empreendedor.objects.all()
    return render(request, 'cadastros/list.html', {'empreendedores': empreendedores})


def add(request):
    if request.method == 'POST':
        form = EmpreendedorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('empreendedor_list')
    else:
        form = EmpreendedorForm()

    return render(request, 'cadastros/create.html', {'form': form})


def update(request, pk):
    empreendedor = get_object_or_404(Empreendedor, pk=pk)

    if request.method == 'POST':
        form = EmpreendedorForm(request.POST, instance=empreendedor)
        if form.is_valid():
            form.save()
            return redirect('empreendedor_list')
    else:
        form = EmpreendedorForm(instance=empreendedor)

    return render(request, 'cadastros/update.html', {'form': form})


def delete(request, pk):
    empreendedor = get_object_or_404(Empreendedor, pk=pk)

    if request.method == 'POST':
        empreendedor.delete()
        return redirect('empreendedor_list')

    return render(request, 'cadastros/delete.html', {'empreendedor': empreendedor})


def detalhar(request, pk):
    empreendedor = get_object_or_404(Empreendedor, pk=pk)
    return render(request, 'cadastros/details.html', {'empreendedor': empreendedor})


# ============== VIEWS DE DOCUMENTO ==============

def documento_list(request):
    documentos = Documento.objects.all()
    return render(request, 'cadastros/documento/list.html', {'documentos': documentos})


def documento_add(request, empreendedor_pk):
    empreendedor = get_object_or_404(Empreendedor, pk=empreendedor_pk)
    
    if request.method == 'POST':
        form = DocumentoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('documento_list')
    else:
        form = DocumentoForm(initial={'empreendedor': empreendedor})
    
    return render(request, 'cadastros/documento/create.html', {'form': form, 'empreendedor': empreendedor})


def documento_update(request, pk):
    documento = get_object_or_404(Documento, pk=pk)
    
    if request.method == 'POST':
        form = DocumentoForm(request.POST, request.FILES, instance=documento)
        if form.is_valid():
            form.save()
            return redirect('documento_list')
    else:
        form = DocumentoForm(instance=documento)
    
    return render(request, 'cadastros/documento/update.html', {'form': form, 'documento': documento})


def documento_delete(request, pk):
    documento = get_object_or_404(Documento, pk=pk)
    
    if request.method == 'POST':
        documento.delete()
        return redirect('documento_list')
    
    return render(request, 'cadastros/documento/delete.html', {'documento': documento})


def documento_detalhar(request, pk):
    documento = get_object_or_404(Documento, pk=pk)
    return render(request, 'cadastros/documento/details.html', {'documento': documento})


# ============== VIEWS DE HISTÓRICO CRÉDITO ==============

def historico_list(request):
    historicos = HistoricoCredito.objects.all()
    return render(request, 'cadastros/historico/list.html', {'historicos': historicos})


def historico_add(request, empreendedor_pk):
    empreendedor = get_object_or_404(Empreendedor, pk=empreendedor_pk)
    
    if request.method == 'POST':
        form = HistoricoCreditoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('historico_list')
    else:
        form = HistoricoCreditoForm(initial={'empreendedor': empreendedor})
    
    return render(request, 'cadastros/historico/create.html', {'form': form, 'empreendedor': empreendedor})


def historico_update(request, pk):
    historico = get_object_or_404(HistoricoCredito, pk=pk)
    
    if request.method == 'POST':
        form = HistoricoCreditoForm(request.POST, instance=historico)
        if form.is_valid():
            form.save()
            return redirect('historico_list')
    else:
        form = HistoricoCreditoForm(instance=historico)
    
    return render(request, 'cadastros/historico/update.html', {'form': form, 'historico': historico})


def historico_delete(request, pk):
    historico = get_object_or_404(HistoricoCredito, pk=pk)
    
    if request.method == 'POST':
        historico.delete()
        return redirect('historico_list')
    
    return render(request, 'cadastros/historico/delete.html', {'historico': historico})


def historico_detalhar(request, pk):
    historico = get_object_or_404(HistoricoCredito, pk=pk)
    return render(request, 'cadastros/historico/details.html', {'historico': historico})

