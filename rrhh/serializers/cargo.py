# rrhh/serializers/cargo.py
from rest_framework import serializers
from rrhh.models import Cargo


class CargoSerializer(serializers.ModelSerializer):

    class Meta:
        model  = Cargo
        fields = ['id', 'nombre_cargo', 'salario', 'descripcion', 'is_active', 'created_at']
        read_only_fields = ['id', 'created_at']

    def validate_nombre_cargo(self, value):
        qs = Cargo.objects.filter(nombre_cargo__iexact=value)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError('Ya existe un cargo con este nombre.')
        return value
