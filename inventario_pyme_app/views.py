from django.shortcuts import render
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from rest_framework import viewsets
from .models import Categoria, Proveedor, Producto, MovimientoInventario, AuditoriaEstado
from .serializers import (
    CategoriaSerializer, ProveedorSerializer, ProductoSerializer,
    MovimientoInventarioSerializer, AuditoriaEstadoSerializer
)
from .forms import (
    RegistroUsuarioForm, CategoriaForm, ProveedorForm, ProductoForm,
    MovimientoInventarioForm, AuditoriaEstadoForm
)


# Vista Pública de Bienvenida (Sin login requerido)
def bienvenida(request):
    contexto = {
        'total_categorias': Categoria.objects.count(),
        'total_proveedores': Proveedor.objects.count(),
        'total_productos': Producto.objects.count(),
        'total_movimientos': MovimientoInventario.objects.count(),
        'total_auditorias': AuditoriaEstado.objects.count(),
    }
    return render(request, 'bienvenida.html', contexto)


def pagina_no_encontrada(request, exception=None):
    return render(request, 'error404.html', status=404)


# Vista Pública de Registro de Nuevos Usuarios
class RegistroUsuarioView(CreateView):
    form_class = RegistroUsuarioForm
    template_name = 'registro.html'
    success_url = reverse_lazy('login')


# =========================================================
# VISTAS BASADAS EN CLASES (CBV) PROTEGIDAS CON LOGIN
# =========================================================

# --- 1. CATEGORÍA ---
class CategoriaListView(LoginRequiredMixin, ListView):
    model = Categoria
    template_name = 'categoria_list.html'
    context_object_name = 'categorias'

class CategoriaDetailView(LoginRequiredMixin, DetailView):
    model = Categoria
    template_name = 'categoria_detail.html'

class CategoriaCreateView(LoginRequiredMixin, CreateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'categoria_form.html'
    success_url = reverse_lazy('categoria_list')

class CategoriaUpdateView(LoginRequiredMixin, UpdateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'categoria_form.html'
    success_url = reverse_lazy('categoria_list')

class CategoriaDeleteView(LoginRequiredMixin, DeleteView):
    model = Categoria
    template_name = 'categoria_confirm_delete.html'
    success_url = reverse_lazy('categoria_list')


# --- 2. PROVEEDOR ---
class ProveedorListView(LoginRequiredMixin, ListView):
    model = Proveedor
    template_name = 'proveedor_list.html'
    context_object_name = 'proveedores'

class ProveedorDetailView(LoginRequiredMixin, DetailView):
    model = Proveedor
    template_name = 'proveedor_detail.html'

class ProveedorCreateView(LoginRequiredMixin, CreateView):
    model = Proveedor
    form_class = ProveedorForm
    template_name = 'proveedor_form.html'
    success_url = reverse_lazy('proveedor_list')

class ProveedorUpdateView(LoginRequiredMixin, UpdateView):
    model = Proveedor
    form_class = ProveedorForm
    template_name = 'proveedor_form.html'
    success_url = reverse_lazy('proveedor_list')

class ProveedorDeleteView(LoginRequiredMixin, DeleteView):
    model = Proveedor
    template_name = 'proveedor_confirm_delete.html'
    success_url = reverse_lazy('proveedor_list')


# --- 3. PRODUCTO ---
class ProductoListView(LoginRequiredMixin, ListView):
    model = Producto
    template_name = 'producto_list.html'
    context_object_name = 'productos'

class ProductoDetailView(LoginRequiredMixin, DetailView):
    model = Producto
    template_name = 'producto_detail.html'

class ProductoCreateView(LoginRequiredMixin, CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'producto_form.html'
    success_url = reverse_lazy('producto_list')

class ProductoUpdateView(LoginRequiredMixin, UpdateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'producto_form.html'
    success_url = reverse_lazy('producto_list')

class ProductoDeleteView(LoginRequiredMixin, DeleteView):
    model = Producto
    template_name = 'producto_confirm_delete.html'
    success_url = reverse_lazy('producto_list')


# --- 4. MOVIMIENTO DE INVENTARIO ---
class MovimientoListView(LoginRequiredMixin, ListView):
    model = MovimientoInventario
    template_name = 'movimiento_list.html'
    context_object_name = 'movimientos'
    ordering = ['-fecha_movimiento']

class MovimientoDetailView(LoginRequiredMixin, DetailView):
    model = MovimientoInventario
    template_name = 'movimiento_detail.html'

class MovimientoCreateView(LoginRequiredMixin, CreateView):
    model = MovimientoInventario
    form_class = MovimientoInventarioForm
    template_name = 'movimiento_form.html'
    success_url = reverse_lazy('movimiento_list')

class MovimientoUpdateView(LoginRequiredMixin, UpdateView):
    model = MovimientoInventario
    form_class = MovimientoInventarioForm
    template_name = 'movimiento_form.html'
    success_url = reverse_lazy('movimiento_list')

class MovimientoDeleteView(LoginRequiredMixin, DeleteView):
    model = MovimientoInventario
    template_name = 'movimiento_confirm_delete.html'
    success_url = reverse_lazy('movimiento_list')


# --- 5. AUDITORÍA DE ESTADO ---
class AuditoriaListView(LoginRequiredMixin, ListView):
    model = AuditoriaEstado
    template_name = 'auditoria_list.html'
    context_object_name = 'auditorias'
    ordering = ['-fecha_cambio']

class AuditoriaDetailView(LoginRequiredMixin, DetailView):
    model = AuditoriaEstado
    template_name = 'auditoria_detail.html'

class AuditoriaCreateView(LoginRequiredMixin, CreateView):
    model = AuditoriaEstado
    form_class = AuditoriaEstadoForm
    template_name = 'auditoria_form.html'
    success_url = reverse_lazy('auditoria_list')

class AuditoriaUpdateView(LoginRequiredMixin, UpdateView):
    model = AuditoriaEstado
    form_class = AuditoriaEstadoForm
    template_name = 'auditoria_form.html'
    success_url = reverse_lazy('auditoria_list')

class AuditoriaDeleteView(LoginRequiredMixin, DeleteView):
    model = AuditoriaEstado
    template_name = 'auditoria_confirm_delete.html'
    success_url = reverse_lazy('auditoria_list')


# =========================================================
# VISTAS PARA API REST (Django REST Framework - Evaluación 2)
# =========================================================
class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class ProveedorViewSet(viewsets.ModelViewSet):
    queryset = Proveedor.objects.all()
    serializer_class = ProveedorSerializer


class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer


class MovimientoInventarioViewSet(viewsets.ModelViewSet):
    queryset = MovimientoInventario.objects.all().order_by('-fecha_movimiento')
    serializer_class = MovimientoInventarioSerializer


class AuditoriaEstadoViewSet(viewsets.ModelViewSet):
    queryset = AuditoriaEstado.objects.all().order_by('-fecha_cambio')
    serializer_class = AuditoriaEstadoSerializer