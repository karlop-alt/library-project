from django.urls import path
from .views import (
    HomeView,
    LibroListView, LibroDetailView, LibroCreateView, LibroUpdateView, LibroDeleteView,
    SocioListView, SocioDetailView, SocioCreateView, SocioUpdateView, SocioDeleteView,
    PrestamoListView, PrestamoDetailView, PrestamoCreateView, PrestamoUpdateView, PrestamoDeleteView,
)

urlpatterns = [
    path("", HomeView.as_view(), name="home"),

    path("libros/", LibroListView.as_view(), name="libro-list"),
    path("libros/nuevo/", LibroCreateView.as_view(), name="libro-create"),
    path("libros/<int:pk>/", LibroDetailView.as_view(), name="libro-detail"),
    path("libros/<int:pk>/editar/", LibroUpdateView.as_view(), name="libro-update"),
    path("libros/<int:pk>/eliminar/", LibroDeleteView.as_view(), name="libro-delete"),

    path("socios/", SocioListView.as_view(), name="socio-list"),
    path("socios/nuevo/", SocioCreateView.as_view(), name="socio-create"),
    path("socios/<int:pk>/", SocioDetailView.as_view(), name="socio-detail"),
    path("socios/<int:pk>/editar/", SocioUpdateView.as_view(), name="socio-update"),
    path("socios/<int:pk>/eliminar/", SocioDeleteView.as_view(), name="socio-delete"),

    path("prestamos/", PrestamoListView.as_view(), name="prestamo-list"),
    path("prestamos/nuevo/", PrestamoCreateView.as_view(), name="prestamo-create"),
    path("prestamos/<int:pk>/", PrestamoDetailView.as_view(), name="prestamo-detail"),
    path("prestamos/<int:pk>/editar/", PrestamoUpdateView.as_view(), name="prestamo-update"),
    path("prestamos/<int:pk>/eliminar/", PrestamoDeleteView.as_view(), name="prestamo-delete"),
]
