from django.shortcuts import render
from .models import *
from .forms import *
from django.contrib import messages

def inicio(request):
    productos = Producto.objects.all()
    return render(request, "inicio.html", {"productos": productos})


def crear_categoria(request):
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            Categoria.objects.create(**form.cleaned_data)
    else:
        form = CategoriaForm()
    return render(request, "form_categoria.html", {"form": form})



def crear_producto(request):
    if request.method == "POST":
        form = ProductoForm(request.POST)
        if form.is_valid():
            categoria = form.cleaned_data["categoria"]

            Producto.objects.create(
                nombre=form.cleaned_data["nombre"],
                precio=form.cleaned_data["precio"],
                descripcion=form.cleaned_data["descripcion"],
                categoria=categoria
            )

            messages.success(request, "✅ Producto agregado correctamente")

            form = ProductoForm()  # 👈 limpia el form después de guardar

    else:
        form = ProductoForm()

    return render(request, "form_producto.html", {"form": form})

def crear_cliente(request):
    if request.method == "POST":
        form = ClienteForm(request.POST)
        if form.is_valid():
            Cliente.objects.create(**form.cleaned_data)
    else:
        form = ClienteForm()
    return render(request, "form_cliente.html", {"form": form})


def buscar_producto(request):
    resultados = None

    if request.GET.get("nombre"):
        nombre = request.GET["nombre"]
        resultados = Producto.objects.filter(nombre__icontains=nombre)

    return render(request, "buscar.html", {"resultados": resultados})