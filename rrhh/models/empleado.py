# rrhh/models/empleado.py
from django.db import models
from .cargo        import Cargo
from .departamento import Departamento


class Empleado(models.Model):
    cedula           = models.CharField(max_length=20, unique=True)
    nombres          = models.CharField(max_length=100)
    apellidos        = models.CharField(max_length=100)
    email            = models.EmailField(unique=True)
    telefono         = models.CharField(max_length=20, blank=True, default='')
    fecha_nacimiento = models.DateField(null=True, blank=True)
    fecha_ingreso    = models.DateField()
    cargo            = models.ForeignKey(Cargo, on_delete=models.PROTECT, related_name='empleados')
    departamento     = models.ForeignKey(Departamento, on_delete=models.PROTECT, related_name='empleados')
    is_active        = models.BooleanField(default=True)
    created_at       = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = 'Empleado'
        verbose_name_plural = 'Empleados'
        ordering            = ['apellidos', 'nombres']

    def __str__(self):
        return f'{self.apellidos}, {self.nombres}'
