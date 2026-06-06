# rrhh/models/asistencia.py
from django.db import models
from .empleado import Empleado


class Asistencia(models.Model):
    ESTADOS = [
        ('Presente',  'Presente'),
        ('Ausente',   'Ausente'),
        ('Tardanza',  'Tardanza'),
        ('Permiso',   'Permiso'),
    ]

    empleado     = models.ForeignKey(Empleado, on_delete=models.PROTECT, related_name='asistencias')
    fecha        = models.DateField()
    hora_entrada = models.TimeField(null=True, blank=True)
    hora_salida  = models.TimeField(null=True, blank=True)
    estado       = models.CharField(max_length=10, choices=ESTADOS, default='Presente')
    observacion  = models.TextField(blank=True, default='')
    created_at   = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = 'Asistencia'
        verbose_name_plural = 'Asistencias'
        ordering            = ['-fecha']
        unique_together     = ['empleado', 'fecha']

    def __str__(self):
        return f'Asistencia {self.empleado} – {self.fecha}'
