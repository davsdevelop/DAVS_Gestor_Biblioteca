from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Libro, Prestamo
from .forms import LibroForm, SocioForm, PrestamoForm, BuscarLibroForm

# Vista para la página de inicio
def inicio(request):
    return render(request, "app/inicio.html")

# Vista para registrar un nuevo libro
def registrar_libro(request):
    if request.method == "POST":
        mi_formulario = LibroForm(request.POST)
        if mi_formulario.is_valid():
            mi_formulario.save() # <-- Django guarda automáticamente todos los campos
            messages.success(request, "¡Libro registrado con éxito!")
            return redirect('inicio')
    else:
        mi_formulario = LibroForm()
    
    return render(request, "app/registrar_libro.html", {"formulario": mi_formulario})

# Vista para registrar un socio
def registrar_socio(request):
    if request.method == "POST":
        mi_formulario = SocioForm(request.POST)
        if mi_formulario.is_valid():
            mi_formulario.save() # <-- Simplificado
            messages.success(request, "¡Socio registrado con éxito!")
            return redirect('inicio')
    else:
        mi_formulario = SocioForm()
    
    return render(request, "app/registrar_socio.html", {"formulario": mi_formulario})

def registrar_prestamo(request):
    if request.method == "POST":
        mi_formulario = PrestamoForm(request.POST)
        if mi_formulario.is_valid():
            mi_formulario.save() 
            messages.success(request, "¡Préstamo registrado con éxito!")
            return redirect('inicio')
    else:
        mi_formulario = PrestamoForm()
    
    return render(request, "app/registrar_prestamo.html", {"formulario": mi_formulario})

# Vista para buscar libros
def buscar_libro(request):
    if request.method == "GET":
        titulo_buscado = request.GET.get("titulo")
        if titulo_buscado:
            libros = Libro.objects.filter(titulo__icontains=titulo_buscado)
            return render(request, "app/resultados_busqueda.html", {"libros": libros, "busqueda": titulo_buscado})
    
    mi_formulario = BuscarLibroForm()
    return render(request, "app/buscar_libro.html", {"formulario": mi_formulario})