from django.contrib import admin
from django.urls import path, include, re_path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# Configuración de la documentación OpenAPI (Swagger y ReDoc)
schema_view = get_schema_view(
    openapi.Info(
        title="API - Sistema de Inventario para PYMEs",
        default_version='v1',
        description=(
            "Documentación oficial de la API REST del Sistema de Inventario para PYMEs. "
            "Incluye gestión de productos, categorías, proveedores, movimientos de inventario "
            "y auditoría, protegidos mediante autenticación por sesión y permisos por rol."
        ),
        contact=openapi.Contact(email="soporte@inventariopyme.cl"),
        license=openapi.License(name="Uso Académico - Evaluación 4"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('inventario_pyme_app.urls')),

    # Rutas de Documentación OpenAPI, Swagger y ReDoc
    re_path(r'^swagger(?P<format>\.json|\.yaml)$', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]

# Manejador de error 404 personalizado
handler404 = 'inventario_pyme_app.views.pagina_no_encontrada'