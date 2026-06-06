# rrhh/views/nomina.py
from rest_framework import viewsets
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from rrhh.models      import Nomina
from rrhh.serializers import NominaSerializer
from rrhh.permissions import IsStaffOrReadOnly
from rrhh.filters     import NominaFilter
from rrhh.pagination  import StandardPagination


class NominaViewSet(viewsets.ModelViewSet):
    queryset           = Nomina.objects.select_related('empleado').all()
    serializer_class   = NominaSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class   = StandardPagination
    filter_backends    = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class    = NominaFilter
    search_fields      = ['empleado__nombres', 'empleado__apellidos']
    ordering_fields    = ['periodo_anio', 'periodo_mes', 'created_at']
    ordering           = ['-periodo_anio', '-periodo_mes']
