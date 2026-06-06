# rrhh/filters.py
import django_filters
from rrhh.models import Cargo, Departamento, Empleado, Asistencia, Permiso, Nomina, ContratoLaboral


class CargoFilter(django_filters.FilterSet):
    nombre_cargo = django_filters.CharFilter(lookup_expr='icontains')

    class Meta:
        model  = Cargo
        fields = ['is_active']


class DepartamentoFilter(django_filters.FilterSet):
    nombre = django_filters.CharFilter(lookup_expr='icontains')

    class Meta:
        model  = Departamento
        fields = ['is_active']


class EmpleadoFilter(django_filters.FilterSet):
    nombres    = django_filters.CharFilter(lookup_expr='icontains')
    apellidos  = django_filters.CharFilter(lookup_expr='icontains')
    cedula     = django_filters.CharFilter(lookup_expr='icontains')

    class Meta:
        model  = Empleado
        fields = ['is_active', 'cargo', 'departamento']


class AsistenciaFilter(django_filters.FilterSet):
    fecha_desde = django_filters.DateFilter(field_name='fecha', lookup_expr='gte')
    fecha_hasta = django_filters.DateFilter(field_name='fecha', lookup_expr='lte')

    class Meta:
        model  = Asistencia
        fields = ['empleado', 'estado']


class PermisoFilter(django_filters.FilterSet):
    class Meta:
        model  = Permiso
        fields = ['empleado', 'tipo_permiso', 'estado']


class NominaFilter(django_filters.FilterSet):
    class Meta:
        model  = Nomina
        fields = ['empleado', 'periodo_mes', 'periodo_anio', 'estado']


class ContratoLaboralFilter(django_filters.FilterSet):
    class Meta:
        model  = ContratoLaboral
        fields = ['empleado', 'tipo_contrato', 'estado']
