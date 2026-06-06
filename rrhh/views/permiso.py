# rrhh/views/permiso.py
from rest_framework import viewsets
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from rrhh.models      import Permiso
from rrhh.serializers import PermisoSerializer
from rrhh.permissions import IsStaffOrReadOnly
from rrhh.filters     import PermisoFilter
from rrhh.pagination  import StandardPagination


class PermisoViewSet(viewsets.ModelViewSet):
    queryset           = Permiso.objects.select_related('empleado').all()
    serializer_class   = PermisoSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class   = StandardPagination
    filter_backends    = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class    = PermisoFilter
    search_fields      = ['empleado__nombres', 'empleado__apellidos']
    ordering_fields    = ['created_at', 'fecha_inicio']
    ordering           = ['-created_at']
