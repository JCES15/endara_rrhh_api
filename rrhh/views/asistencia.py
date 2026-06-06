# rrhh/views/asistencia.py
from rest_framework import viewsets
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from rrhh.models      import Asistencia
from rrhh.serializers import AsistenciaSerializer
from rrhh.permissions import IsStaffOrReadOnly
from rrhh.filters     import AsistenciaFilter
from rrhh.pagination  import StandardPagination


class AsistenciaViewSet(viewsets.ModelViewSet):
    queryset           = Asistencia.objects.select_related('empleado').all()
    serializer_class   = AsistenciaSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class   = StandardPagination
    filter_backends    = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class    = AsistenciaFilter
    search_fields      = ['empleado__nombres', 'empleado__apellidos']
    ordering_fields    = ['fecha', 'created_at']
    ordering           = ['-fecha']
