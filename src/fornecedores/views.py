from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from fornecedores.handler import FornecedoresHandler
from fornecedores.forms import FornecedoresForm
from .models import Fornecedores
from django.core.paginator import Paginator
from django.views.decorators.http import require_http_methods

from django.contrib import messages

# API 
@require_http_methods(["GET"])
def rest_get(request):
    handler = FornecedoresHandler()
    result = handler.get_paginate(request)
    return result.response()

@require_http_methods(["POST"])
def rest_add(request):
    handler = FornecedoresHandler()
    result = handler.add(request)
    return result.response()

@require_http_methods(["POST"])
def rest_update(request):
    handler = FornecedoresHandler()
    result = handler.update(request)
    return result.response()

@require_http_methods(["POST"])
def rest_delete(request):
    handler = FornecedoresHandler()
    result = handler.delete(request)
    return result.response()

# RENDER

def get(request):
    handler = FornecedoresHandler()
    result = handler.get_paginate(request)
    if result.error:
        messages.add_message(request, messages.ERROR, result.message)
    else: 
        messages.add_message(request, messages.SUCCESS, result.message)
    return render(request, 'fornecedores.html', {'fornecedor': result})

@require_http_methods(["POST", "GET"])
def add(request):
    form = FornecedoresForm()
    if request.method == "GET":
        return render(request, 'fornecedores.form.html', {'form': form})
    else :
        handler = FornecedoresHandler()
        result = handler.add(request)
        if result.error:
            messages.add_message(request, messages.ERROR, result.message)
        else: 
            messages.add_message(request, messages.SUCCESS, result.message)
        return render(request, 'fornecedores.form.html', {'fornecedor': result , 'form': form})

@require_http_methods(["POST"])
def update(request):
    handler = FornecedoresHandler()
    result = handler.update(request)
    if result.error:
        messages.add_message(request, messages.ERROR, result.message)
    else: 
        messages.add_message(request, messages.SUCCESS, result.message)
    form = FornecedoresForm()
    return render(request, 'index.html', {'fornecedor': result.result['data'], 'form': form})

@require_http_methods(["POST"])
def delete(request):
    handler = FornecedoresHandler()
    result = handler.delete(request)
    if result.error:
        messages.add_message(request, messages.ERROR, result.message)
    else: 
        messages.add_message(request, messages.SUCCESS, result.message)
    return render(request, 'index.html', {'fornecedor': result.result['data']})
