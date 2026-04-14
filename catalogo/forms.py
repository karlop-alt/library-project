from django import forms
from .models import Libro, Socio, Prestamo


class DateInput(forms.DateInput):
    input_type = "date"


class BootstrapModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            widget = field.widget
            if isinstance(widget, forms.CheckboxInput):
                widget.attrs.setdefault("class", "form-check-input")
            else:
                existing = widget.attrs.get("class", "")
                widget.attrs["class"] = (existing + " form-control").strip()


class LibroForm(BootstrapModelForm):
    class Meta:
        model = Libro
        fields = ["titulo", "autor", "isbn", "anio", "disponible"]


class SocioForm(BootstrapModelForm):
    class Meta:
        model = Socio
        fields = ["nombre", "email", "telefono"]


class PrestamoForm(BootstrapModelForm):
    class Meta:
        model = Prestamo
        fields = ["libro", "socio", "fecha_prestamo", "fecha_devolucion"]
        widgets = {
            "fecha_prestamo": DateInput(),
            "fecha_devolucion": DateInput(),
        }
