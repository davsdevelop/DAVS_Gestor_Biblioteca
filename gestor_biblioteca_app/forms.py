from django import forms
from .models import Libro, Socio, Prestamo

class LibroForm(forms.ModelForm):
    class Meta:
        model = Libro
        fields = ['titulo', 'autor', 'genero', 'anio_publicacion']
        labels = {
            'anio_publicacion': 'Año de Publicación'
        }

class SocioForm(forms.ModelForm):
    class Meta:
        model = Socio
        fields = ['nombre', 'apellido', 'email', 'numero_socio']
        labels = {
            'numero_socio': 'Número de Socio'
        }

class PrestamoForm(forms.ModelForm):
    class Meta:
        model = Prestamo
        fields = ['libro', 'socio', 'fecha_prestamo', 'entregado']
        labels = {
            'fecha_prestamo': 'Fecha de Préstamo'
        }
        widgets = {
            'fecha_prestamo': forms.DateInput(attrs={'type': 'date'})
        }

class BuscarLibroForm(forms.Form):
    # Este se queda igual porque no guarda datos, solo es para buscar
    titulo = forms.CharField(max_length=100, required=False, label="Título del Libro")