from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import TemplateView
from django.views.generic.edit import CreateView, DeleteView, UpdateView
from django.views.generic.detail import DetailView
from django.views.generic.list import ListView

from .forms import LibroForm, SocioForm, PrestamoForm
from .models import Libro, Socio, Prestamo


class HomeView(TemplateView):
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["total_libros"] = Libro.objects.count()
        context["total_socios"] = Socio.objects.count()
        context["total_prestamos"] = Prestamo.objects.count()
        context["libros_disponibles"] = Libro.objects.filter(disponible=True).count()
        return context


class LibroListView(ListView):
    model = Libro
    template_name = "catalogo/libro_list.html"
    context_object_name = "libros"
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        q = self.request.GET.get("q", "")
        disponible = self.request.GET.get("disponible", "")
        anio = self.request.GET.get("anio", "")

        if q:
            queryset = queryset.filter(
                Q(titulo__icontains=q)
                | Q(autor__icontains=q)
                | Q(isbn__icontains=q)
            )
        if disponible in ["true", "false"]:
            queryset = queryset.filter(disponible=(disponible == "true"))
        if anio:
            queryset = queryset.filter(anio=anio)
        return queryset


class LibroDetailView(DetailView):
    model = Libro
    template_name = "catalogo/libro_detail.html"
    context_object_name = "libro"


class LibroCreateView(CreateView):
    model = Libro
    form_class = LibroForm
    template_name = "catalogo/libro_form.html"


class LibroUpdateView(UpdateView):
    model = Libro
    form_class = LibroForm
    template_name = "catalogo/libro_form.html"


class LibroDeleteView(DeleteView):
    model = Libro
    template_name = "catalogo/confirm_delete.html"
    success_url = reverse_lazy("libro-list")


class SocioListView(ListView):
    model = Socio
    template_name = "catalogo/socio_list.html"
    context_object_name = "socios"
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        q = self.request.GET.get("q", "")
        if q:
            queryset = queryset.filter(
                Q(nombre__icontains=q)
                | Q(email__icontains=q)
                | Q(telefono__icontains=q)
            )
        return queryset


class SocioDetailView(DetailView):
    model = Socio
    template_name = "catalogo/socio_detail.html"
    context_object_name = "socio"


class SocioCreateView(CreateView):
    model = Socio
    form_class = SocioForm
    template_name = "catalogo/socio_form.html"


class SocioUpdateView(UpdateView):
    model = Socio
    form_class = SocioForm
    template_name = "catalogo/socio_form.html"


class SocioDeleteView(DeleteView):
    model = Socio
    template_name = "catalogo/confirm_delete.html"
    success_url = reverse_lazy("socio-list")


class PrestamoListView(ListView):
    model = Prestamo
    template_name = "catalogo/prestamo_list.html"
    context_object_name = "prestamos"
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset().select_related("libro", "socio")
        q = self.request.GET.get("q", "")
        estado = self.request.GET.get("estado", "")

        if q:
            queryset = queryset.filter(
                Q(libro__titulo__icontains=q)
                | Q(socio__nombre__icontains=q)
                | Q(libro__isbn__icontains=q)
            )
        if estado == "activos":
            queryset = queryset.filter(fecha_devolucion__isnull=True)
        elif estado == "devueltos":
            queryset = queryset.filter(fecha_devolucion__isnull=False)
        return queryset


class PrestamoDetailView(DetailView):
    model = Prestamo
    template_name = "catalogo/prestamo_detail.html"
    context_object_name = "prestamo"


class PrestamoCreateView(CreateView):
    model = Prestamo
    form_class = PrestamoForm
    template_name = "catalogo/prestamo_form.html"


class PrestamoUpdateView(UpdateView):
    model = Prestamo
    form_class = PrestamoForm
    template_name = "catalogo/prestamo_form.html"


class PrestamoDeleteView(DeleteView):
    model = Prestamo
    template_name = "catalogo/confirm_delete.html"
    success_url = reverse_lazy("prestamo-list")
