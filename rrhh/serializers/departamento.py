# rrhh/serializers/departamento.py
from rest_framework import serializers
from rrhh.models import Departamento


class DepartamentoSerializer(serializers.ModelSerializer):

    class Meta:
        model  = Departamento
        fields = ['id', 'nombre', 'descripcion', 'is_active', 'created_at']
        read_only_fields = ['id', 'created_at']

    def validate_nombre(self, value):
        qs = Departamento.objects.filter(nombre__iexact=value)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError('Ya existe un departamento con este nombre.')
        return value
