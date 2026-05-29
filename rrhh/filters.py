# rrhh/filters.py
import django_filters
from rrhh.models import Cargo


class CargoFilter(django_filters.FilterSet):
    name_cargo = django_filters.CharFilter(lookup_expr='icontains')

    class Meta:
        model  = Cargo
        fields = ['is_active']