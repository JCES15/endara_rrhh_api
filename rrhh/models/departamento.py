# rrhh/models/departamento.py
from django.db import models


class Departamento(models.Model):
    nombre      = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True, default='')
    is_active   = models.BooleanField(default=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = 'Departamento'
        verbose_name_plural = 'Departamentos'
        ordering            = ['nombre']

    def __str__(self):
        return self.nombre
