from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Libro
from .forms import LibroForm
from django.db.models import Q

# Listar libros 
@login_required
def listar_libros(request):
    query = request.GET.get('q', '') 
    if query:
        libros = Libro.objects.filter(
            Q(titulo__icontains=query) | 
            Q(autor__icontains=query) | 
            Q(isbn__icontains=query)
        )
    else:
        libros = Libro.objects.all().order_by('-id')
    return render(request, 'libros/listar_libros.html', {'libros': libros, 'query': query})


# Crear libro 
@login_required
def crear_libro(request):
    if request.method == 'POST':
        form = LibroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_libros')
    else:
        form = LibroForm()
    return render(request, 'libros/formulario_libro.html', {'form': form, 'titulo_vista': 'Crear Libro'})

# Editar libro 
@login_required
def editar_libro(request, id):
    libro = get_object_or_404(Libro, id=id)
    if request.method == 'POST':
        form = LibroForm(request.POST, instance=libro)
        if form.is_valid():
            form.save()
            return redirect('listar_libros')
    else:
        form = LibroForm(instance=libro)
    return render(request, 'libros/formulario_libro.html', {'form': form, 'titulo_vista': 'Editar Libro'})

# Eliminar libro 
@login_required
def eliminar_libro(request, id):
    libro = get_object_or_404(Libro, id=id)
    if request.method == 'POST':
        libro.delete()
        return redirect('listar_libros')
    return render(request, 'libros/confirmar_eliminacion.html', {'libro': libro})