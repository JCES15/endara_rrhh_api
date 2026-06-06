# rrhh/serializers/asistencia.py
from rest_framework import serializers
from rrhh.models import Asistencia
from .empleado import EmpleadoSerializer


class AsistenciaSerializer(serializers.ModelSerializer):
    empleado_detalle = EmpleadoSerializer(source='empleado', read_only=True)

    class Meta:
        model  = Asistencia
        fields = [
            'id', 'empleado', 'empleado_detalle',
            'fecha', 'hora_entrada', 'hora_salida',
            'estado', 'observacion', 'created_at',
        ]
        read_only_fields = ['id', 'created_at', 'empleado_detalle']
