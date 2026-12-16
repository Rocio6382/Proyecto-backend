from django.urls import path, include
from django.contrib.auth import views as auth_views
from rest_framework.routers import DefaultRouter
from . import views
from .forms import LoginForm

# Crear enrutador de Django REST Framework
router = DefaultRouter()
router.register(r'categorias', views.CategoriaViewSet)
router.register(r'proveedores', views.ProveedorViewSet)
router.register(r'productos', views.ProductoViewSet)
router.register(r'movimientos', views.MovimientoInventarioViewSet)
router.register(r'auditoria-estados', views.AuditoriaEstadoViewSet)

urlpatterns = [
    # 1. Vista Pública de Bienvenida
    path('', views.bienvenida, name='bienvenida'),

    # 2. Autenticación y Registro de Usuarios
    path('login/', auth_views.LoginView.as_view(
        template_name='login.html',
        authentication_form=LoginForm,
        redirect_authenticated_user=True
    ), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('registro/', views.RegistroUsuarioView.as_view(), name='registro'),

    # 3. Rutas API REST bajo '/api/'
    path('api/', include(router.urls)),

    # 4. Rutas CRUD Web - Categorías
    path('categorias/', views.CategoriaListView.as_view(), name='categoria_list'),
    path('categorias/<int:pk>/', views.CategoriaDetailView.as_view(), name='categoria_detail'),
    path('categorias/nueva/', views.CategoriaCreateView.as_view(), name='categoria_create'),
    path('categorias/<int:pk>/editar/', views.CategoriaUpdateView.as_view(), name='categoria_update'),
    path('categorias/<int:pk>/eliminar/', views.CategoriaDeleteView.as_view(), name='categoria_delete'),

    # 5. Rutas CRUD Web - Proveedores
    path('proveedores/', views.ProveedorListView.as_view(), name='proveedor_list'),
    path('proveedores/<int:pk>/', views.ProveedorDetailView.as_view(), name='proveedor_detail'),
    path('proveedores/nuevo/', views.ProveedorCreateView.as_view(), name='proveedor_create'),
    path('proveedores/<int:pk>/editar/', views.ProveedorUpdateView.as_view(), name='proveedor_update'),
    path('proveedores/<int:pk>/eliminar/', views.ProveedorDeleteView.as_view(), name='proveedor_delete'),

    # 6. Rutas CRUD Web - Productos
    path('productos/', views.ProductoListView.as_view(), name='producto_list'),
    path('productos/<int:pk>/', views.ProductoDetailView.as_view(), name='producto_detail'),
    path('productos/nuevo/', views.ProductoCreateView.as_view(), name='producto_create'),
    path('productos/<int:pk>/editar/', views.ProductoUpdateView.as_view(), name='producto_update'),
    path('productos/<int:pk>/eliminar/', views.ProductoDeleteView.as_view(), name='producto_delete'),

    # 7. Rutas CRUD Web - Movimientos de Inventario
    path('movimientos/', views.MovimientoListView.as_view(), name='movimiento_list'),
    path('movimientos/<int:pk>/', views.MovimientoDetailView.as_view(), name='movimiento_detail'),
    path('movimientos/nuevo/', views.MovimientoCreateView.as_view(), name='movimiento_create'),
    path('movimientos/<int:pk>/editar/', views.MovimientoUpdateView.as_view(), name='movimiento_update'),
    path('movimientos/<int:pk>/eliminar/', views.MovimientoDeleteView.as_view(), name='movimiento_delete'),

    # 8. Rutas CRUD Web - Auditoría de Estados
    path('auditorias/', views.AuditoriaListView.as_view(), name='auditoria_list'),
    path('auditorias/<int:pk>/', views.AuditoriaDetailView.as_view(), name='auditoria_detail'),
    path('auditorias/nueva/', views.AuditoriaCreateView.as_view(), name='auditoria_create'),
    path('auditorias/<int:pk>/editar/', views.AuditoriaUpdateView.as_view(), name='auditoria_update'),
    path('auditorias/<int:pk>/eliminar/', views.AuditoriaDeleteView.as_view(), name='auditoria_delete'),
]