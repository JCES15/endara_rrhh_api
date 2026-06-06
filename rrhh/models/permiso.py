# rrhh/models/permiso.py
from django.db import models
from .empleado import Empleado


class Permiso(models.Model):
    TIPOS = [
        ('Vacaciones', 'Vacaciones'),
        ('Enfermedad', 'Enfermedad'),
        ('Personal',   'Personal'),
        ('Maternidad', 'Maternidad'),
        ('Paternidad', 'Paternidad'),
    ]
    ESTADOS = [
        ('Pendiente',  'Pendiente'),
        ('Aprobado',   'Aprobado'),
        ('Rechazado',  'Rechazado'),
    ]

    empleado          = models.ForeignKey(Empleado, on_delete=models.PROTECT, related_name='permisos')
    tipo_permiso      = models.CharField(max_length=15, choices=TIPOS)
    fecha_inicio      = models.DateField()
    fecha_fin         = models.DateField()
    dias_solicitados  = models.PositiveSmallIntegerField()
    motivo            = models.TextField(blank=True, default='')
    estado            = models.CharField(max_length=10, choices=ESTADOS, default='Pendiente')
    created_at        = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = 'Permiso'
        verbose_name_plural = 'Permisos'
        ordering            = ['-created_at']

    def __str__(self):
        return f'Permiso {self.tipo_permiso} – {self.empleado}'
