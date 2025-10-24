from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def lista_pedidos(request):
    return HttpResponse("Os Pedidos são, X-Burguer, X-Bacon")
