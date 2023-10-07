from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from fornecedores.handler import FornecedoresHandler
from .models import Fornecedores
from django.core.paginator import Paginator
from django.views.decorators.http import require_http_methods


@require_http_methods(["GET"])
def index(request):
    handler = FornecedoresHandler()
    response = handler.get_paginate(request)
    return render(request, "index.html", response)

@require_http_methods(["POST"])
def add(request):
    handler = FornecedoresHandler()
    result = handler.add(request)
    return result.response

@require_http_methods(["POST"])
def delete(request):
    handler = FornecedoresHandler()
    result = handler.delete(request)
    return result.response()