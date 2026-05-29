# rrhh/admin.py
from django.contrib import admin
from rrhh.models import Cargo


@admin.register(Cargo)
class cargoAdmin(admin.ModelAdmin):
    list_display        = ['id', 'nombre_cargo', 'salario', 'descripcion','is_active', 'created_at']
    list_filter         = ['is_active']
    search_fields       = ['nombre_cargo']
  