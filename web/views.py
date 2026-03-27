from django.shortcuts import render
from .models import Produto

# Create your views here.

def index(request):
    return render(request, 'web/index.html')

def sobre(request):
    return render(request, 'web/sobre.html')

def recuperar_produto(request, id):
    produto = Produto.objects.get(pk=id)
    return render(request, 'web/produto.html', {'produto': produto})

def buscar_todos_produtos(request):
    produtos = Produto.objects.all()
    return render(request, 'web/lista_produtos.html', {'produtos': produtos})