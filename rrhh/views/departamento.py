# rrhh/views/departamento.py
from rest_framework import viewsets
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from rrhh.models              import Departamento
from rrhh.serializers         import DepartamentoSerializer
from rrhh.permissions         import IsStaffOrReadOnly
from rrhh.filters             import DepartamentoFilter
from rrhh.pagination          import StandardPagination


class DepartamentoViewSet(viewsets.ModelViewSet):
    queryset           = Departamento.objects.all()
    serializer_class   = DepartamentoSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class   = StandardPagination
    filter_backends    = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class    = DepartamentoFilter
    search_fields      = ['nombre', 'descripcion']
    ordering_fields    = ['nombre', 'created_at']
    ordering           = ['nombre']
