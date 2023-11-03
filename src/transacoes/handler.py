import os
from django.core.paginator import Paginator
from common.handler_result import HandlerResult
from transacoes.forms import TransacoesForm
from transacoes.models import Transacoes
from django.db.models import Q
from anexo.forms import AnexoForm

class TransacoesHandler():
    def __init__(self):
        pass
    def _transacoes_dict(self, formdata):
        return {
            'id': formdata.id,
           ' tipo_transacao': formdata.tipo_transacao.id,
            'tipo_entrada': formdata.tipo_entrada,
            'tipo_saida': formdata.tipo_saida,
            'tipo_realocacao': formdata.tipo_realocacao,
            'status': formdata.status.id,
            'setor': formdata.setor.id,
            'inventario_insumo': formdata.inventario_insumo,
            'inventario_ativo': formdata.inventario_ativo,
        }


    def get_paginate(self, request):
        query = Q()
        parameter_mapping = {
            'id': 'id',
            'tipo_transacao': 'tipo_transacao',
            'tipo_entrada': 'tipo_entrada',
            'tipo_saida': 'tipo_saida',
            'tipo_realocacao': 'tipo_realocacao',
            'status': 'status',
            'setor': 'setor',
            'inventario_insumo': 'inventario_insumo',
            'inventario_ativo': 'inventario_ativo',
        }
        for parameter, field in parameter_mapping.items():
            value = request.GET.get(parameter)
            if value is not None:
                query &= Q(**{field: value})
        transacao = Transacoes.objects.filter(query)
        page_number = request.GET.get("page", 1)
        paginator = Paginator(transacao, 10)
        page_obj = paginator.get_page(page_number)
        transacaos = [
            self._transacoes_dict(transacao)
            for transacao in page_obj
        ]
        return HandlerResult('Pesquisa realizada com sucesso!',
                            data=transacaos,
                         pagination=paginator)

    def add(self, request):
        form = TransacoesForm(request.POST, request.FILES)
        
        if form.is_valid():
            # Se o formulário
            novo_transacao = form.instance
            novo_transacao.valor_total = 100.0
            novo_transacao.save()
            form_anexo = AnexoForm(request.POST, request.FILES, instancia=request.resolver_match.app_name, id_operacao=novo_transacao.id)
            form_anexo.is_valid()
            form_anexo.save()
            
            
            return HandlerResult('Produto Criado com sucesso!',
                                 self._transacoes_dict(novo_transacao),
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
            transacao = Transacoes.objects.get(id=_id)
            form = TransacoesForm(request.POST, instance=transacao)
            if not form.is_valid():
                return HandlerResult('Formulario inválido!', error=True, data=form.errors,
                                    status_code=400)
            data = form.save()
            data = self._transacoes_dict(data)
            return HandlerResult('Produto alterado com sucesso', data=data)
        except Exception as e:
            return HandlerResult('Produto não encontrado', error=True, status_code=500, data=str(e))

    def delete(self, request):
        _id = request.POST.get("id")
        if not _id or not _id.isnumeric():
            return HandlerResult("ID inválido", error=True, status_code=400)
        _id = int(_id)
        data = dict(id=_id)
        transacao = Transacoes.objects.filter(id=_id).exists()
        if transacao:
            transacao = Transacoes.objects.filter(id=_id).delete()
            return HandlerResult("Produto excluído com sucesso", data=data)
        return HandlerResult("Produto não encontrado", data=data, status_code=404)

class SetorUserHandler():
    def __init__(self):
        pass
 

    def get_paginate(self, request):
        get_by_id = request.GET.get("id") or False
        get_by_nome = request.GET.get("nome") or False
        per_page = int(request.GET.get("per_page", 50) )
        if get_by_id:
             transacao = SetorUser.objects.filter(id=get_by_id)
        elif get_by_nome:
            transacao = SetorUser.objects.filter(nome__icontains=get_by_nome)
        else:
            transacao = SetorUser.objects.all()
        page_number = request.GET.get("page") or 1
        paginator = Paginator(transacao, per_page)
        page_obj = paginator.get_page(page_number)
        transacao_page = paginator.page(page_number)
        transacaos = [
            self._transacao_dict(transacao)
            for transacao in page_obj
        ]
 
        return HandlerResult('Pesquisa realizada com sucesso!',
                             data=transacaos,
                             pagination=paginator)

    # def add(self, request):
    #     form = TransacoesForm(request.POST, request.FILES)
    #     if form.is_valid():
    #         # Se o formulário
    #         novo_transacao = form.save()
    #         return HandlerResult('Produto Criado com sucesso!',
    #                              {'id': novo_transacao.id},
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
    #     transacao = Transacoes.objects.filter(id=_id).exists()
    #     if transacao:
    #         transacao = Transacoes.objects.filter(id=_id).delete()
    #         return HandlerResult("Produto excluído com sucesso", data=data)
    #     return HandlerResult("Produto não encontrado", data=data, status_code=404)
