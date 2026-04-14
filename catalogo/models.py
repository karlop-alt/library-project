from django.db import models
from django.urls import reverse


class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=150)
    isbn = models.CharField(max_length=13, unique=True)
    anio = models.PositiveIntegerField("año")
    disponible = models.BooleanField(default=True)

    class Meta:
        ordering = ["titulo"]
        verbose_name = "Libro"
        verbose_name_plural = "Libros"

    def __str__(self):
        return f"{self.titulo} - {self.autor}"

    def get_absolute_url(self):
        return reverse("libro-detail", kwargs={"pk": self.pk})


class Socio(models.Model):
    nombre = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20)

    class Meta:
        ordering = ["nombre"]
        verbose_name = "Socio"
        verbose_name_plural = "Socios"

    def __str__(self):
        return self.nombre

    def get_absolute_url(self):
        return reverse("socio-detail", kwargs={"pk": self.pk})


class Prestamo(models.Model):
    libro = models.ForeignKey(Libro, on_delete=models.CASCADE, related_name="prestamos")
    socio = models.ForeignKey(Socio, on_delete=models.CASCADE, related_name="prestamos")
    fecha_prestamo = models.DateField("fecha_préstamo")
    fecha_devolucion = models.DateField("fecha_devolución", blank=True, null=True)

    class Meta:
        ordering = ["-fecha_prestamo"]
        verbose_name = "Préstamo"
        verbose_name_plural = "Préstamos"

    def __str__(self):
        return f"{self.libro.titulo} -> {self.socio.nombre}"

    def get_absolute_url(self):
        return reverse("prestamo-detail", kwargs={"pk": self.pk})
