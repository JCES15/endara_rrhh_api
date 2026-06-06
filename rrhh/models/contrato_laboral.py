# rrhh/models/contrato_laboral.py
from django.db import models
from .empleado import Empleado


class ContratoLaboral(models.Model):
    TIPOS = [
        ('Indefinido',  'Indefinido'),
        ('Plazo Fijo',  'Plazo Fijo'),
        ('Por Obra',    'Por Obra'),
        ('Eventual',    'Eventual'),
    ]
    ESTADOS = [
        ('Activo',      'Activo'),
        ('Finalizado',  'Finalizado'),
        ('Rescindido',  'Rescindido'),
    ]

    empleado         = models.ForeignKey(Empleado, on_delete=models.PROTECT, related_name='contratos')
    tipo_contrato    = models.CharField(max_length=20, choices=TIPOS, default='Indefinido')
    fecha_inicio     = models.DateField()
    fecha_fin        = models.DateField(null=True, blank=True)
    salario_acordado = models.DecimalField(max_digits=10, decimal_places=2)
    estado           = models.CharField(max_length=15, choices=ESTADOS, default='Activo')
    observaciones    = models.TextField(blank=True, default='')
    created_at       = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = 'Contrato Laboral'
        verbose_name_plural = 'Contratos Laborales'
        ordering            = ['-created_at']

    def __str__(self):
        return f'Contrato {self.tipo_contrato} – {self.empleado}'
