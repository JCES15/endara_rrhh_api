# rrhh/serializers/empleado.py
from rest_framework import serializers
from rrhh.models import Empleado
from .cargo        import CargoSerializer
from .departamento import DepartamentoSerializer


class EmpleadoSerializer(serializers.ModelSerializer):
    cargo_detalle        = CargoSerializer(source='cargo', read_only=True)
    departamento_detalle = DepartamentoSerializer(source='departamento', read_only=True)

    class Meta:
        model  = Empleado
        fields = [
            'id', 'cedula', 'nombres', 'apellidos', 'email', 'telefono',
            'fecha_nacimiento', 'fecha_ingreso',
            'cargo', 'cargo_detalle',
            'departamento', 'departamento_detalle',
            'is_active', 'created_at',
        ]
        read_only_fields = ['id', 'created_at', 'cargo_detalle', 'departamento_detalle']
