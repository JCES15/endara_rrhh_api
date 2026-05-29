# rrhh/models/cargo.py
from django.db import models


class Cargo(models.Model):
    nombre_cargo = models.CharField(max_length=100, unique=True)
    salario      = models.DecimalField(max_digits=10, decimal_places=2)
    descripcion = models.TextField(blank=True, default='')
    is_active   = models.BooleanField(default=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = 'Cargo'
        verbose_name_plural = 'Cargos'
        ordering            = ['nombre_cargo']

    def __str__(self):
        return self.nombre_cargo