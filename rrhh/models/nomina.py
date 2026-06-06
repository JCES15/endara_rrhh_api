# rrhh/models/nomina.py
from django.db import models
from .empleado import Empleado


class Nomina(models.Model):
    ESTADOS = [
        ('Pendiente', 'Pendiente'),
        ('Pagado',    'Pagado'),
        ('Anulado',   'Anulado'),
    ]
    MESES = [(i, str(i)) for i in range(1, 13)]

    empleado       = models.ForeignKey(Empleado, on_delete=models.PROTECT, related_name='nominas')
    periodo_mes    = models.PositiveSmallIntegerField(choices=MESES)
    periodo_anio   = models.PositiveIntegerField()
    salario_base   = models.DecimalField(max_digits=10, decimal_places=2)
    bonificaciones = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    deducciones    = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_pagar    = models.DecimalField(max_digits=10, decimal_places=2)
    fecha_pago     = models.DateField(null=True, blank=True)
    estado         = models.CharField(max_length=10, choices=ESTADOS, default='Pendiente')
    created_at     = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = 'Nómina'
        verbose_name_plural = 'Nóminas'
        ordering            = ['-periodo_anio', '-periodo_mes']
        unique_together     = ['empleado', 'periodo_mes', 'periodo_anio']

    def __str__(self):
        return f'Nómina {self.empleado} – {self.periodo_mes}/{self.periodo_anio}'
