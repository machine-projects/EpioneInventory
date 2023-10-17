import os
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from common.handler import CommonHandler
from common.handler_result import HandlerResult
from produtos.forms import ProdutosForm
from produtos.models import Produtos
from django.conf import settings

class ProdutosHandler():
    def __init__(self):
        pass
    def _produto_dict(self, produto):
        return {
                'id': produto.id,
                "nome": produto.nome,
                "tipo": produto.tipo,
                "valor_compra": produto.valor_compra,
                "prazo_validade": produto.prazo_validade,
                "quantidade_disponivel": produto.quantidade_disponivel,
                'imagem': str(produto.imagem.url) if produto.imagem and produto.imagem.url else None

            }

    def get_paginate(self, request):
        get_by_id = request.GET.get("id") or False
        get_by_nome = request.GET.get("nome") or False
        if get_by_id:
             produto = Produtos.objects.filter(id=get_by_id)
        elif get_by_nome:
            produto = Produtos.objects.filter(nome__icontains=get_by_nome)
        else:
            produto = Produtos.objects.all()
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
        form = ProdutosForm(request.POST, request.FILES)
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
            produto = Produtos.objects.get(id=_id)
            
            form = ProdutosForm(request.POST, request.FILES, instance=produto)
            if not form.is_valid():
                return HandlerResult('Formulario inválido!', error=True, data=form.errors,
                                    status_code=400)
            is_image = request.FILES.get('imagem')
            if (is_image):
                file = Produtos.objects.get(id=_id).imagem
                if file:
                    os.remove(file)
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
        produto = Produtos.objects.filter(id=_id).exists()
        if produto:
            file = Produtos.objects.get(id=_id).imagem
            if file and os.path.exists(file):
                os.remove(file)
            produto = Produtos.objects.filter(id=_id).delete()
            return HandlerResult("Produto excluído com sucesso", data=data)
        return HandlerResult("Produto não encontrado", data=data, status_code=404)
    
