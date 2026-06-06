# rrhh/serializers/nomina.py
from rest_framework import serializers
from rrhh.models import Nomina
from .empleado import EmpleadoSerializer


class NominaSerializer(serializers.ModelSerializer):
    empleado_detalle = EmpleadoSerializer(source='empleado', read_only=True)

    class Meta:
        model  = Nomina
        fields = [
            'id', 'empleado', 'empleado_detalle',
            'periodo_mes', 'periodo_anio',
            'salario_base', 'bonificaciones', 'deducciones', 'total_pagar',
            'fecha_pago', 'estado', 'created_at',
        ]
        read_only_fields = ['id', 'created_at', 'empleado_detalle']
