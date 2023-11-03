from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from transacoes.forms import TransacoesForm
from transacoes.handler import TransacoesHandler
from .models import Transacoes
from django.core.paginator import Paginator
from django.views.decorators.http import require_http_methods

from django.contrib import messages

# API 
@require_http_methods(["GET"])
def rest_get(request):
    handler = TransacoesHandler()
    result = handler.get_paginate(request)
    return result.response()

@require_http_methods(["POST"])
def rest_add(request):
    handler = TransacoesHandler()
    result = handler.add(request)
    return result.response()

@require_http_methods(["POST"])
def rest_update(request):
    handler = TransacoesHandler()
    result = handler.update(request)
    return result.response()

@require_http_methods(["POST"])
def rest_delete(request):
    handler = TransacoesHandler()
    result = handler.delete(request)
    return result.response()

# RENDER

def get(request):
    handler = TransacoesHandler()
    result = handler.get_paginate(request)
    if result.error:
        messages.add_message(request, messages.ERROR, result.message)
    else: 
        messages.add_message(request, messages.SUCCESS, result.message)
    return render(request, 'transacoes.html', {'produto': result.result['data']})
        
@require_http_methods(["POST", "GET"])
def add(request):
    if request.method == "GET":
        form = TransacoesForm
        return render(request, 'transacoes.form.html', {'form': form})
    if request.method == "POST":
        handler = TransacoesHandler()
        result = handler.add(request)
        if result.error:
            messages.add_message(request, messages.ERROR, result.message)
        else: 
            messages.add_message(request, messages.SUCCESS, result.message)
        return render(request, 'index.html', {'produto': result.result['data']})

@require_http_methods(["POST"])
def update(request):
    handler = TransacoesHandler()
    result = handler.update(request)
    if result.error:
        messages.add_message(request, messages.ERROR, result.message)
    else: 
        messages.add_message(request, messages.SUCCESS, result.message)
    return render(request, 'index.html', {'produto': result.result['data']})

@require_http_methods(["POST"])
def delete(request):
    handler = TransacoesHandler()
    result = handler.delete(request)
    if result.error:
        messages.add_message(request, messages.ERROR, result.message)
    else: 
        messages.add_message(request, messages.SUCCESS, result.message)
    return render(request, 'index.html', {'produto': result.result['data']})
