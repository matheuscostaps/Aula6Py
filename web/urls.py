# inicio/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('sobre', views.sobre, name='sobre'),
    path('teste_produto/<int:id>', views.recuperar_produto,name='teste'),
    path('produtos', views.buscar_todos_produtos, name='produtos')
]
