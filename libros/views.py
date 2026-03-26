from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Libro
from .forms import LibroForm

@login_required
def listar_libros(request):
    query = request.GET.get('q', '') 
    error = request.GET.get('error', '')
    exito = request.GET.get('exito', '')
    
    if query:
        libros = Libro.objects.filter(
            Q(titulo__icontains=query) | Q(autor__icontains=query) | Q(isbn__icontains=query)
        )
    else:
        libros = Libro.objects.all().order_by('-id')
        
    return render(request, 'libros/listar_libros.html', {
        'libros': libros, 'query': query, 'error': error, 'exito': exito
    })

@login_required
def crear_libro(request):
    if request.method == 'POST':
        form = LibroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/libros/?exito=true')
        else:
            return redirect('/libros/?error=duplicado')
    return redirect('listar_libros')

@login_required
def editar_libro(request, id):
    libro = get_object_or_404(Libro, id=id)
    if request.method == 'POST':
        form = LibroForm(request.POST, instance=libro)
        if form.is_valid():
            form.save()
            return redirect('/libros/?exito=true')
        else:
            return redirect('/libros/?error=duplicado')
    return redirect('listar_libros')

@login_required
def eliminar_libro(request, id):
    libro = get_object_or_404(Libro, id=id)
    if request.method == 'POST':
        libro.delete()
        return redirect('/libros/?exito=true')
    return redirect('listar_libros')