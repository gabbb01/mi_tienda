from django.shortcuts import render, get_object_or_404
from .models import Product

# Página de inicio
def inicio(request):
    return render(request, 'inicio.html')

# Catálogo (Lista de 5 productos)
def catalogo(request):
    productos = Product.objects.all() # Obtiene todos los productos [cite: 221]
    return render(request, 'catalogo.html', {'productos': productos})

# Detalle del producto
def detalle(request, product_id):
    producto = get_object_or_404(Product, pk=product_id)
    return render(request, 'detalle.html', {'producto': producto})