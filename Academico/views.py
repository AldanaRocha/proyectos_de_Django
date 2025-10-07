from django.shortcuts import render, redirect
from .models import Curso   

def home(request):
    cursos=Curso.objects.all()
    return render (request,'GestionCursos.html',{'cursos':cursos})



def registrarcurso(request):
    codigo=request.POST['textCod']
    nombre=request.POST['textNombre']
    creditos=request.POST['numCred']

    cursos=Curso.objects.create(codigo=codigo,nombre=nombre,creditos=creditos)
    return redirect('/')

def edicioncurso(request,codigo):
    curso=Curso.objects.get(codigo=codigo)
    return render(request,'edicioncurso.html',{"curso":curso})

def editarcurso(request):
    codigo=request.POST['textCod']
    nombre=request.POST['textNombre']
    creditos=request.POST['numCred']

    curso=Curso.objects.get(codigo=codigo)
    curso.nombre= nombre
    curso.creditos = creditos
    curso.save()

    return redirect('/')


def eliminarcurso(request, codigo):
    curso=Curso.objects.get(codigo=codigo)
    curso.delete()
    return redirect('/')