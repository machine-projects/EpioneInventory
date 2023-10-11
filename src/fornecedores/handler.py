from django.core.paginator import Paginator
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from common.handler_result import HandlerResult
from fornecedores.forms import FornecedoresForm
from fornecedores.models import Fornecedores


class FornecedoresHandler():
    def __init__(self):
        pass

    def get_paginate(self, request):
        fornecedor = Fornecedores.objects.all()
        page_number = request.GET.get("page") or 1
        paginator = Paginator(fornecedor, 10)
        page_obj = paginator.get_page(page_number)
        fornecedor_page = paginator.page(page_number)
        fornecedores = [
            {
                'id': fornecedor.id,
                'nome': fornecedor.nome,
                'endereco': fornecedor.endereco,
                'telefone': fornecedor.telefone,
                'email': fornecedor.email,
                'imagem': fornecedor.imagem,
            }
            for fornecedor in page_obj
        ]
        return HandlerResult('Pesquisa realizada com sucesso!',
                             data=fornecedores,
                             pagination=paginator)

    def add(self, request):
        form = FornecedoresForm(request.POST)
        if form.is_valid():
            # Se o formulário
            novo_fornecedor = form.save()
            return HandlerResult('Fornecedor Criado com sucesso!',
                                 {'id': novo_fornecedor.id},
                                 status_code=201)
        return HandlerResult('Formulario Invalido!',
                             data=dict(form.errors),
                             error=True,
                             status_code=400)

    def update(self, request):
        _id = request.POST.get("id")
        if not _id or not _id.isnumeric():

            return HandlerResult('ID inválido!', error=True,
                                 status_code=400)
        _id = int(_id)
        fornecedor = Fornecedores.objects.filter(id=_id).exists()
        if fornecedor:
            data = Fornecedores.objects.filter(id=_id).update()
            return HandlerResult('Fornecedor excluído com sucesso', data=data)
        return HandlerResult('Fornecedor não encontrado', error=True, status_code=404)

    def delete(self, request):
        _id = request.POST.get("id")
        if not _id or not _id.isnumeric():
            return HandlerResult("ID inválido", error=True, status_code=400)
        _id = int(_id)
        data = dict(id=_id)
        fornecedor = Fornecedores.objects.filter(data).exists()
        if fornecedor:
            Fornecedores.objects.exclude(data)
            return HandlerResult("Fornecedor excluído com sucesso", data=data)
        return HandlerResult("Fornecedor não encontrado", data=data, status_code=404)
