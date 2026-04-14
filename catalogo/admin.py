from django.contrib import admin
from .models import Libro, Socio, Prestamo


@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    list_display = ("titulo", "autor", "isbn", "anio", "disponible")
    search_fields = ("titulo", "autor", "isbn")
    list_filter = ("disponible", "anio")


@admin.register(Socio)
class SocioAdmin(admin.ModelAdmin):
    list_display = ("nombre", "email", "telefono")
    search_fields = ("nombre", "email", "telefono")


@admin.register(Prestamo)
class PrestamoAdmin(admin.ModelAdmin):
    list_display = ("libro", "socio", "fecha_prestamo", "fecha_devolucion")
    search_fields = ("libro__titulo", "socio__nombre")
    list_filter = ("fecha_prestamo", "fecha_devolucion")
    autocomplete_fields = ("libro", "socio")
