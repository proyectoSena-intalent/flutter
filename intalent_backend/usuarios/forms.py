from django import forms
from .models import Servicio


class ServicioForm(forms.ModelForm):

    class Meta:
        model = Servicio

        fields = [
            'nombre',
            'categoria',
            'descripcion',
            'precio',
        ]

        labels = {
            'nombre': 'Nombre del servicio',
            'categoria': 'Categoría',
            'descripcion': 'Descripción',
            'precio': 'Precio',
        }

        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'placeholder': 'Ejemplo: Electricista a domicilio'
                }
            ),

            'descripcion': forms.Textarea(
                attrs={
                    'placeholder': 'Describe el servicio que ofreces',
                    'rows': 5
                }
            ),

            'precio': forms.NumberInput(
                attrs={
                    'placeholder': 'Ejemplo: 60000',
                    'min': '0'
                }
            ),
        }


class RegistroConsentimientoForm(forms.Form):
    acepta_terminos = forms.BooleanField(
        required=True,
        initial=False,
        error_messages={'required': 'Debes aceptar los Términos y Condiciones.'}
    )
    autoriza_datos = forms.BooleanField(
        required=True,
        initial=False,
        error_messages={'required': 'Debes autorizar el tratamiento de datos personales.'}
    )

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get('acepta_terminos') is not True:
            self.add_error('acepta_terminos', 'La aceptación de los Términos y Condiciones es obligatoria.')
        if cleaned_data.get('autoriza_datos') is not True:
            self.add_error('autoriza_datos', 'La autorización de tratamiento de datos es obligatoria.')
        return cleaned_data
