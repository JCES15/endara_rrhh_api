# store/serializers/Cargo.py
from rest_framework import serializers
from django.utils.text import slugify
from rrhh.models import Cargo


class CargoSerializer(serializers.ModelSerializer):
  

    class Meta:
        model  = Cargo
        fields = [
            'id', 'nombre_cargo', 'salario', 'description',
            'is_active', 'created_at',
        ]
        read_only_fields = ['id', 'created_at']


    def validate_nombre(self, value):
        qs = Cargo.objects.filter(nombre__iexact=value)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError('A Cargo with this nombre already exists.')
        return value