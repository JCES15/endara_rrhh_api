# rrhh/serializers/contrato_laboral.py
from rest_framework import serializers
from rrhh.models import ContratoLaboral
from .empleado import EmpleadoSerializer


class ContratoLaboralSerializer(serializers.ModelSerializer):
    empleado_detalle = EmpleadoSerializer(source='empleado', read_only=True)

    class Meta:
        model  = ContratoLaboral
        fields = [
            'id', 'empleado', 'empleado_detalle',
            'tipo_contrato', 'fecha_inicio', 'fecha_fin',
            'salario_acordado', 'estado', 'observaciones', 'created_at',
        ]
        read_only_fields = ['id', 'created_at', 'empleado_detalle']
