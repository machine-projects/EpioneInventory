from django.shortcuts import render
from django.http import HttpResponse
from .models import Fornecedores
from django.core.paginator import Paginator

# Create your views here.
def index(request):
    fornecedor = Fornecedores.objects.all()
    page_number = request.GET.get("page") or 1
    paginator = Paginator(fornecedor, 10) 
    page_obj = paginator.get_page(page_number)
    fornecedor_page = paginator.page(page_number)
    return render(request, "index.html", {"page_obj": page_obj, 'fornecedores': fornecedor_page})