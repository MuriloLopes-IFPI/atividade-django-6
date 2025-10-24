from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def lista_clientes(request):
    return HttpResponse("Os Clientes de hoje são, João, José, Maria")