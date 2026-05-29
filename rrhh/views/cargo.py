# rrhh/views/cargo.py
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Count

from rrhh.models               import Cargo
from rrhh.serializers.cargo import CargoSerializer
from rrhh.permissions          import IsStaffOrReadOnly
from rrhh.filters              import CargoFilter
from rrhh.pagination           import StandardPagination


class CargoViewSet(viewsets.ModelViewSet):
    queryset           = Cargo.objects.all()
    serializer_class   = CargoSerializer
    permission_classes = [IsStaffOrReadOnly]
    pagination_class   = StandardPagination
    filter_backends    = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class    = CargoFilter
    search_fields      = ['nombre_cargo', 'description']
    ordering_fields    = ['nombre_cargo', 'created_at']
    ordering           = ['nombre_cargo']

    @action(detail=True, methods=['get'], url_path='products')
    def active_products(self, request, pk=None):
        """
        Esta acción retorna lista vacía hasta la Etapa 4.
        Una vez creado el modelo Product se actualiza en la sección 4.6.1.
        """
        return Response([])

    @action(detail=False, methods=['get'], url_path='stats')
    def stats(self, request):
        qs = Cargo.objects.annotate(num_empleados=Count('empleados', distinct=True))
        return Response({
            'total':    qs.count(),
            'active':   qs.filter(is_active=True).count(),
            'inactive': qs.filter(is_active=False).count(),
            'detail': [
                {
                    'id':           c.id,
                    'nombre_cargo':         c.nombre_cargo,
                    'num_empleados': c.num_empleados,
                    'is_active':    c.is_active,
                }
                for c in qs.order_by('nombre_cargo')
            ],
        })