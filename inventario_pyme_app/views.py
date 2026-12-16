from django.shortcuts import render
from django.urls import reverse_lazy
from django.core.exceptions import PermissionDenied
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from rest_framework import viewsets
from rest_framework.permissions import DjangoModelPermissions
from .models import Categoria, Proveedor, Producto, MovimientoInventario, AuditoriaEstado
from .serializers import (
    CategoriaSerializer, ProveedorSerializer, ProductoSerializer,
    MovimientoInventarioSerializer, AuditoriaEstadoSerializer
)
from .forms import (
    RegistroUsuarioForm, CategoriaForm, ProveedorForm, ProductoForm,
    MovimientoInventarioForm, AuditoriaEstadoForm
)


# =========================================================
# MIXIN BASE DE SEGURIDAD (AUTENTICACIÓN + PERMISOS CRUD)
# =========================================================
class VistaProtegidaMixin(LoginRequiredMixin, PermissionRequiredMixin):
    """
    Combina LoginRequiredMixin y PermissionRequiredMixin:
    - Si no está autenticado -> redirige al login.
    - Si está autenticado pero sin permiso -> lanza 403 Forbidden.
    """
    def handle_no_permission(self):
        if not self.request.user.is_authenticated:
            return super().handle_no_permission()
        raise PermissionDenied("No tienes permisos suficientes para acceder a este recurso.")


# =========================================================
# VISTAS PÚBLICAS Y GESTIÓN DE SESIONES
# =========================================================
def bienvenida(request):
    # Uso explícito de sesiones de Django para registrar visitas en la sesión actual
    visitas = request.session.get('visitas_bienvenida', 0) + 1
    request.session['visitas_bienvenida'] = visitas

    contexto = {
        'total_categorias': Categoria.objects.count(),
        'total_proveedores': Proveedor.objects.count(),
        'total_productos': Producto.objects.count(),
        'total_movimientos': MovimientoInventario.objects.count(),
        'total_auditorias': AuditoriaEstado.objects.count(),
        'visitas_sesion': visitas,
    }
    return render(request, 'bienvenida.html', contexto)


def pagina_no_encontrada(request, exception=None):
    return render(request, 'error404.html', status=404)


class RegistroUsuarioView(CreateView):
    form_class = RegistroUsuarioForm
    template_name = 'registro.html'
    success_url = reverse_lazy('login')


# =========================================================
# VISTAS BASADAS EN CLASES (CBV) PROTEGIDAS CON LOGIN Y PERMISOS
# =========================================================

# --- 1. CATEGORÍA ---
class CategoriaListView(VistaProtegidaMixin, ListView):
    model = Categoria
    template_name = 'categoria_list.html'
    context_object_name = 'categorias'
    permission_required = 'inventario_pyme_app.view_categoria'


class CategoriaDetailView(VistaProtegidaMixin, DetailView):
    model = Categoria
    template_name = 'categoria_detail.html'
    permission_required = 'inventario_pyme_app.view_categoria'


class CategoriaCreateView(VistaProtegidaMixin, CreateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'categoria_form.html'
    success_url = reverse_lazy('categoria_list')
    permission_required = 'inventario_pyme_app.add_categoria'


class CategoriaUpdateView(VistaProtegidaMixin, UpdateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'categoria_form.html'
    success_url = reverse_lazy('categoria_list')
    permission_required = 'inventario_pyme_app.change_categoria'


class CategoriaDeleteView(VistaProtegidaMixin, DeleteView):
    model = Categoria
    template_name = 'categoria_confirm_delete.html'
    success_url = reverse_lazy('categoria_list')
    permission_required = 'inventario_pyme_app.delete_categoria'


# --- 2. PROVEEDOR ---
class ProveedorListView(VistaProtegidaMixin, ListView):
    model = Proveedor
    template_name = 'proveedor_list.html'
    context_object_name = 'proveedores'
    permission_required = 'inventario_pyme_app.view_proveedor'


class ProveedorDetailView(VistaProtegidaMixin, DetailView):
    model = Proveedor
    template_name = 'proveedor_detail.html'
    permission_required = 'inventario_pyme_app.view_proveedor'


class ProveedorCreateView(VistaProtegidaMixin, CreateView):
    model = Proveedor
    form_class = ProveedorForm
    template_name = 'proveedor_form.html'
    success_url = reverse_lazy('proveedor_list')
    permission_required = 'inventario_pyme_app.add_proveedor'


class ProveedorUpdateView(VistaProtegidaMixin, UpdateView):
    model = Proveedor
    form_class = ProveedorForm
    template_name = 'proveedor_form.html'
    success_url = reverse_lazy('proveedor_list')
    permission_required = 'inventario_pyme_app.change_proveedor'


class ProveedorDeleteView(VistaProtegidaMixin, DeleteView):
    model = Proveedor
    template_name = 'proveedor_confirm_delete.html'
    success_url = reverse_lazy('proveedor_list')
    permission_required = 'inventario_pyme_app.delete_proveedor'


# --- 3. PRODUCTO ---
class ProductoListView(VistaProtegidaMixin, ListView):
    model = Producto
    template_name = 'producto_list.html'
    context_object_name = 'productos'
    permission_required = 'inventario_pyme_app.view_producto'


class ProductoDetailView(VistaProtegidaMixin, DetailView):
    model = Producto
    template_name = 'producto_detail.html'
    permission_required = 'inventario_pyme_app.view_producto'


class ProductoCreateView(VistaProtegidaMixin, CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'producto_form.html'
    success_url = reverse_lazy('producto_list')
    permission_required = 'inventario_pyme_app.add_producto'


class ProductoUpdateView(VistaProtegidaMixin, UpdateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'producto_form.html'
    success_url = reverse_lazy('producto_list')
    permission_required = 'inventario_pyme_app.change_producto'


class ProductoDeleteView(VistaProtegidaMixin, DeleteView):
    model = Producto
    template_name = 'producto_confirm_delete.html'
    success_url = reverse_lazy('producto_list')
    permission_required = 'inventario_pyme_app.delete_producto'


# --- 4. MOVIMIENTO DE INVENTARIO ---
class MovimientoListView(VistaProtegidaMixin, ListView):
    model = MovimientoInventario
    template_name = 'movimiento_list.html'
    context_object_name = 'movimientos'
    ordering = ['-fecha_movimiento']
    permission_required = 'inventario_pyme_app.view_movimientoinventario'


class MovimientoDetailView(VistaProtegidaMixin, DetailView):
    model = MovimientoInventario
    template_name = 'movimiento_detail.html'
    permission_required = 'inventario_pyme_app.view_movimientoinventario'


class MovimientoCreateView(VistaProtegidaMixin, CreateView):
    model = MovimientoInventario
    form_class = MovimientoInventarioForm
    template_name = 'movimiento_form.html'
    success_url = reverse_lazy('movimiento_list')
    permission_required = 'inventario_pyme_app.add_movimientoinventario'


class MovimientoUpdateView(VistaProtegidaMixin, UpdateView):
    model = MovimientoInventario
    form_class = MovimientoInventarioForm
    template_name = 'movimiento_form.html'
    success_url = reverse_lazy('movimiento_list')
    permission_required = 'inventario_pyme_app.change_movimientoinventario'


class MovimientoDeleteView(VistaProtegidaMixin, DeleteView):
    model = MovimientoInventario
    template_name = 'movimiento_confirm_delete.html'
    success_url = reverse_lazy('movimiento_list')
    permission_required = 'inventario_pyme_app.delete_movimientoinventario'


# --- 5. AUDITORÍA DE ESTADO ---
class AuditoriaListView(VistaProtegidaMixin, ListView):
    model = AuditoriaEstado
    template_name = 'auditoria_list.html'
    context_object_name = 'auditorias'
    ordering = ['-fecha_cambio']
    permission_required = 'inventario_pyme_app.view_auditoriaestado'


class AuditoriaDetailView(VistaProtegidaMixin, DetailView):
    model = AuditoriaEstado
    template_name = 'auditoria_detail.html'
    permission_required = 'inventario_pyme_app.view_auditoriaestado'


class AuditoriaCreateView(VistaProtegidaMixin, CreateView):
    model = AuditoriaEstado
    form_class = AuditoriaEstadoForm
    template_name = 'auditoria_form.html'
    success_url = reverse_lazy('auditoria_list')
    permission_required = 'inventario_pyme_app.add_auditoriaestado'


class AuditoriaUpdateView(VistaProtegidaMixin, UpdateView):
    model = AuditoriaEstado
    form_class = AuditoriaEstadoForm
    template_name = 'auditoria_form.html'
    success_url = reverse_lazy('auditoria_list')
    permission_required = 'inventario_pyme_app.change_auditoriaestado'


class AuditoriaDeleteView(VistaProtegidaMixin, DeleteView):
    model = AuditoriaEstado
    template_name = 'auditoria_confirm_delete.html'
    success_url = reverse_lazy('auditoria_list')
    permission_required = 'inventario_pyme_app.delete_auditoriaestado'


# =========================================================
# VISTAS PARA API REST (Django REST Framework + OpenAPI)
# =========================================================
class CategoriaViewSet(viewsets.ModelViewSet):
    """API REST para gestionar las categorías de productos del inventario."""
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    permission_classes = [DjangoModelPermissions]


class ProveedorViewSet(viewsets.ModelViewSet):
    """API REST para gestionar los proveedores asociados al inventario."""
    queryset = Proveedor.objects.all()
    serializer_class = ProveedorSerializer
    permission_classes = [DjangoModelPermissions]


class ProductoViewSet(viewsets.ModelViewSet):
    """API REST para gestionar el catálogo de productos, stock y precios."""
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    permission_classes = [DjangoModelPermissions]


class MovimientoInventarioViewSet(viewsets.ModelViewSet):
    """API REST para registrar y consultar entradas, salidas y ajustes de stock."""
    queryset = MovimientoInventario.objects.all().order_by('-fecha_movimiento')
    serializer_class = MovimientoInventarioSerializer
    permission_classes = [DjangoModelPermissions]


class AuditoriaEstadoViewSet(viewsets.ModelViewSet):
    """API REST para auditar el historial de cambios de estado de los productos."""
    queryset = AuditoriaEstado.objects.all().order_by('-fecha_cambio')
    serializer_class = AuditoriaEstadoSerializer
    permission_classes = [DjangoModelPermissions]