import os
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from common.handler import CommonHandler
from common.handler_result import HandlerResult
from fornecedores.forms import FornecedoresForm
from fornecedores.models import Fornecedores
from django.conf import settings

class FornecedoresHandler():
    def __init__(self):
        pass
    def _fornecedores_dict(self, formdata):
        return {
            "id": formdata.id,
            "nome":  formdata.nome,
            'endereco': formdata.endereco,
            'telefone': formdata.telefone,
            'email': formdata.email,
            'imagem': formdata.imagem,
        }
    x =  'telefone'
    def get_paginate(self, request):
        get_by_id = request.GET.get("id") or False
        get_by_nome = request.GET.get("nome") or False
        if get_by_id:
             fornecedor = Fornecedores.objects.filter(id=get_by_id)
        elif get_by_nome:
            fornecedor = Fornecedores.objects.filter(nome__icontains=get_by_nome)
        else:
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
                'imagem': str(fornecedor.imagem.url) if fornecedor.imagem and fornecedor.imagem.url else None

            }
            for fornecedor in page_obj
        ]
 
        return HandlerResult('Pesquisa realizada com sucesso!',
                             data=fornecedores,
                             pagination=paginator)

    def add(self, request):
        form = FornecedoresForm(request.POST, request.FILES)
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
        try:
            _id = request.POST.get("id")
            if not _id or not _id.isnumeric():
                return HandlerResult('ID inválido!', error=True,
                                    status_code=400)
            _id = int(_id)
            produto = Fornecedores.objects.get(id=_id)
            form = FornecedoresForm(request.POST, request.FILES, instance=produto)
            if not form.is_valid():
                return HandlerResult('Formulario inválido!', error=True, data=form.errors,
                                    status_code=400)
            is_image = request.FILES.get('imagem')
            if (is_image):
                file = Fornecedores.objects.get(id=_id).imagem
                if file:
                    os.remove(file)
            data = form.save()
            data = self._fornecedores_dict(data)
            return HandlerResult('Produto alterado com sucesso', data=data)
        except Exception as e:
            return HandlerResult('Produto não encontrado', error=True, status_code=500, data=dict(e))

    def delete(self, request):
        _id = request.POST.get("id")
        if not _id or not _id.isnumeric():
            return HandlerResult("ID inválido", error=True, status_code=400)
        _id = int(_id)
        data = dict(id=_id)
        fornecedor = Fornecedores.objects.filter(data).exists()
        if fornecedor:
            file = Fornecedores.objects.get(id=_id).imagem
            if file and os.path.exists(file):
                os.remove(file)
            Fornecedores.objects.exclude(data)
            return HandlerResult("Fornecedor excluído com sucesso", data=data)
        return HandlerResult("Fornecedor não encontrado", data=data, status_code=404)
    
