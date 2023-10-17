import os
from django.core.paginator import Paginator
from common.handler_result import HandlerResult
from setores.forms import SetoresForm
from setores.models import Setores, SetorUser

class SetoresHandler():
    def __init__(self):
        pass
    def _setores_dict(self, formdata):
        return {
            'id': formdata.id,
            'nome': formdata.nome,
            'descricao': formdata.descricao,
        }


    def get_paginate(self, request):
        get_by_id = request.GET.get("id") or False
        get_by_nome = request.GET.get("nome") or False
        if get_by_id:
             setor = Setores.objects.filter(id=get_by_id)
        elif get_by_nome:
            setor = Setores.objects.filter(nome__icontains=get_by_nome)
        else:
            setor = Setores.objects.all()
        page_number = request.GET.get("page") or 1
        paginator = Paginator(setor, 10)
        page_obj = paginator.get_page(page_number)
        setor_page = paginator.page(page_number)
        setors = [
            self._setores_dict(setor)
            for setor in page_obj
        ]
 
        return HandlerResult('Pesquisa realizada com sucesso!',
                             data=setors,
                             pagination=paginator)

    def add(self, request):
        form = SetoresForm(request.POST, request.FILES)
        if form.is_valid():
            # Se o formulário
            novo_setor = form.save()
            return HandlerResult('Produto Criado com sucesso!',
                                 self._setores_dict(novo_setor),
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
            setor = Setores.objects.get(id=_id)
            form = SetoresForm(request.POST, instance=setor)
            if not form.is_valid():
                return HandlerResult('Formulario inválido!', error=True, data=form.errors,
                                    status_code=400)
            data = form.save()
            data = self._setores_dict(data)
            return HandlerResult('Produto alterado com sucesso', data=data)
        except Exception as e:
            return HandlerResult('Produto não encontrado', error=True, status_code=500, data=str(e))

    def delete(self, request):
        _id = request.POST.get("id")
        if not _id or not _id.isnumeric():
            return HandlerResult("ID inválido", error=True, status_code=400)
        _id = int(_id)
        data = dict(id=_id)
        setor = Setores.objects.filter(id=_id).exists()
        if setor:
            setor = Setores.objects.filter(id=_id).delete()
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
             setor = SetorUser.objects.filter(id=get_by_id)
        elif get_by_nome:
            setor = SetorUser.objects.filter(nome__icontains=get_by_nome)
        else:
            setor = SetorUser.objects.all()
        page_number = request.GET.get("page") or 1
        paginator = Paginator(setor, int(per_page))
        page_obj = paginator.get_page(page_number)
        setor_page = paginator.page(page_number)
        setors = [
            self._setor_dict(setor)
            for setor in page_obj
        ]
 
        return HandlerResult('Pesquisa realizada com sucesso!',
                             data=setors,
                             pagination=paginator)

    # def add(self, request):
    #     form = SetoresForm(request.POST, request.FILES)
    #     if form.is_valid():
    #         # Se o formulário
    #         novo_setor = form.save()
    #         return HandlerResult('Produto Criado com sucesso!',
    #                              {'id': novo_setor.id},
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
    #     setor = Setores.objects.filter(id=_id).exists()
    #     if setor:
    #         setor = Setores.objects.filter(id=_id).delete()
    #         return HandlerResult("Produto excluído com sucesso", data=data)
    #     return HandlerResult("Produto não encontrado", data=data, status_code=404)
