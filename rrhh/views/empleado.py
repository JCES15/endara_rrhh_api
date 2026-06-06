# rrhh/views/empleado.py
from rest_framework import viewsets
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from rrhh.models      import Empleado
from rrhh.serializers import EmpleadoSerializer
from rrhh.permissions import IsStaffOrReadOnly
from rrhh.filters     import EmpleadoFilter
from rrhh.pagination  import StandardPagination


class EmpleadoViewSet(viewsets.ModelViewSet):
    queryset           = Empleado.objects.select_related('cargo', 'departamento').all()
    serializer_class   = EmpleadoSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class   = StandardPagination
    filter_backends    = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class    = EmpleadoFilter
    search_fields      = ['cedula', 'nombres', 'apellidos', 'email']
    ordering_fields    = ['apellidos', 'nombres', 'fecha_ingreso', 'created_at']
    ordering           = ['apellidos', 'nombres']
