# rrhh/views/contrato_laboral.py
from rest_framework import viewsets
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from rrhh.models      import ContratoLaboral
from rrhh.serializers import ContratoLaboralSerializer
from rrhh.permissions import IsStaffOrReadOnly
from rrhh.filters     import ContratoLaboralFilter
from rrhh.pagination  import StandardPagination


class ContratoLaboralViewSet(viewsets.ModelViewSet):
    queryset           = ContratoLaboral.objects.select_related('empleado').all()
    serializer_class   = ContratoLaboralSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class   = StandardPagination
    filter_backends    = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class    = ContratoLaboralFilter
    search_fields      = ['empleado__nombres', 'empleado__apellidos', 'empleado__cedula']
    ordering_fields    = ['created_at', 'fecha_inicio']
    ordering           = ['-created_at']
