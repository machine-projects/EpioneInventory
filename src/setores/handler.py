import os
from django.core.paginator import Paginator
from common.handler_result import HandlerResult
from setores.forms import SetoresForm
from setores.models import Setores, SetorUser

class SetoresHandler():
    def __init__(self):
        pass


    def get_paginate(self, request):
        get_by_id = request.GET.get("id") or False
        get_by_nome = request.GET.get("nome") or False
        if get_by_id:
             produto = Setores.objects.filter(id=get_by_id)
        elif get_by_nome:
            produto = Setores.objects.filter(nome__icontains=get_by_nome)
        else:
            produto = Setores.objects.all()
        page_number = request.GET.get("page") or 1
        paginator = Paginator(produto, 10)
        page_obj = paginator.get_page(page_number)
        produto_page = paginator.page(page_number)
        produtos = [
            self._produto_dict(produto)
            for produto in page_obj
        ]
 
        return HandlerResult('Pesquisa realizada com sucesso!',
                             data=produtos,
                             pagination=paginator)

    def add(self, request):
        form = SetoresForm(request.POST, request.FILES)
        if form.is_valid():
            # Se o formulário
            novo_produto = form.save()
            return HandlerResult('Produto Criado com sucesso!',
                                 {'id': novo_produto.id},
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
            produto = Setores.objects.get(id=_id)
            form = SetoresForm(request.POST, instance=produto)
            if not form.is_valid():
                return HandlerResult('Formulario inválido!', error=True, data=form.errors,
                                    status_code=400)
            data = form.save()
            data = self._produto_dict(data)
            return HandlerResult('Produto alterado com sucesso', data=data)
        except Exception as e:
            return HandlerResult('Produto não encontrado', error=True, status_code=500, data=dict(e))

    def delete(self, request):
        _id = request.POST.get("id")
        if not _id or not _id.isnumeric():
            return HandlerResult("ID inválido", error=True, status_code=400)
        _id = int(_id)
        data = dict(id=_id)
        produto = Setores.objects.filter(id=_id).exists()
        if produto:
            produto = Setores.objects.filter(id=_id).delete()
            return HandlerResult("Produto excluído com sucesso", data=data)
        return HandlerResult("Produto não encontrado", data=data, status_code=404)

class SetorUserHandler():
    def __init__(self):
        pass
 

    def get_paginate(self, request):
        get_by_id = request.GET.get("id") or False
        get_by_nome = request.GET.get("nome") or False
        per_page = request.GET.get("per_page") or 50
        if get_by_id:
             produto = SetorUser.objects.filter(id=get_by_id)
        elif get_by_nome:
            produto = SetorUser.objects.filter(nome__icontains=get_by_nome)
        else:
            produto = SetorUser.objects.all()
        page_number = request.GET.get("page") or 1
        paginator = Paginator(produto, int(per_page))
        page_obj = paginator.get_page(page_number)
        produto_page = paginator.page(page_number)
        produtos = [
            self._produto_dict(produto)
            for produto in page_obj
        ]
 
        return HandlerResult('Pesquisa realizada com sucesso!',
                             data=produtos,
                             pagination=paginator)

    # def add(self, request):
    #     form = SetoresForm(request.POST, request.FILES)
    #     if form.is_valid():
    #         # Se o formulário
    #         novo_produto = form.save()
    #         return HandlerResult('Produto Criado com sucesso!',
    #                              {'id': novo_produto.id},
    #                              status_code=201)
    #     return HandlerResult('Formulario Invalido!',
    #                          data=dict(form.errors),
    #                          error=True,
    #                          status_code=400)


    # def delete(self, request):
    #     _id = request.POST.get("id")
    #     if not _id or not _id.isnumeric():
    #         return HandlerResult("ID inválido", error=True, status_code=400)
    #     _id = int(_id)
    #     data = dict(id=_id)
    #     produto = Setores.objects.filter(id=_id).exists()
    #     if produto:
    #         produto = Setores.objects.filter(id=_id).delete()
    #         return HandlerResult("Produto excluído com sucesso", data=data)
    #     return HandlerResult("Produto não encontrado", data=data, status_code=404)
