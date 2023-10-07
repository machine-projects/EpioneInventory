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
        response = {"page_obj": page_obj, 'fornecedores': fornecedor_page}
        return response

    def add(self, request):
        form = FornecedoresForm(request.POST)
        if form.is_valid():
            # Se o formulário 
            novo_fornecedor = form.save()
            return HandlerResult({'id': novo_fornecedor.id}, 201)
        
        return HandlerResult({"error": form.errors}, 400)
         
    
    def delete(self, request):
        _id = request.POST.get("id")
        if not _id or not _id.isnumeric():
            return HandlerResult({'error': "ID inválido"}, 400)
        _id = int(_id)
        fornecedor = Fornecedores.objects.filter(id=_id).exists()
        if fornecedor:
            Fornecedores.objects.exclude(id=_id)
            return HandlerResult({'success': "Fornecedor excluído com sucesso"}, 200)
        return HandlerResult({"error": "Fornecedor não encontrado"}, 404)
