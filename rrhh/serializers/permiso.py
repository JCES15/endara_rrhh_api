# rrhh/serializers/permiso.py
from rest_framework import serializers
from rrhh.models import Permiso
from .empleado import EmpleadoSerializer


class PermisoSerializer(serializers.ModelSerializer):
    empleado_detalle = EmpleadoSerializer(source='empleado', read_only=True)

    class Meta:
        model  = Permiso
        fields = [
            'id', 'empleado', 'empleado_detalle',
            'tipo_permiso', 'fecha_inicio', 'fecha_fin',
            'dias_solicitados', 'motivo', 'estado', 'created_at',
        ]
        read_only_fields = ['id', 'created_at', 'empleado_detalle']
