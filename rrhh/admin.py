from django.contrib import admin
from rrhh.models import Cargo, Departamento, Empleado, ContratoLaboral, Nomina, Asistencia, Permiso


@admin.register(Cargo)
class CargoAdmin(admin.ModelAdmin):
    list_display  = ['id', 'nombre_cargo', 'salario', 'is_active', 'created_at']
    list_filter   = ['is_active']
    search_fields = ['nombre_cargo']


@admin.register(Departamento)
class DepartamentoAdmin(admin.ModelAdmin):
    list_display  = ['id', 'nombre', 'is_active', 'created_at']
    list_filter   = ['is_active']
    search_fields = ['nombre']


@admin.register(Empleado)
class EmpleadoAdmin(admin.ModelAdmin):
    list_display  = ['id', 'cedula', 'apellidos', 'nombres', 'cargo', 'departamento', 'is_active']
    list_filter   = ['is_active', 'cargo', 'departamento']
    search_fields = ['cedula', 'nombres', 'apellidos', 'email']


@admin.register(ContratoLaboral)
class ContratoLaboralAdmin(admin.ModelAdmin):
    list_display  = ['id', 'empleado', 'tipo_contrato', 'fecha_inicio', 'estado']
    list_filter   = ['tipo_contrato', 'estado']
    search_fields = ['empleado__nombres', 'empleado__apellidos']


@admin.register(Nomina)
class NominaAdmin(admin.ModelAdmin):
    list_display  = ['id', 'empleado', 'periodo_mes', 'periodo_anio', 'total_pagar', 'estado']
    list_filter   = ['estado', 'periodo_anio']
    search_fields = ['empleado__nombres', 'empleado__apellidos']


@admin.register(Asistencia)
class AsistenciaAdmin(admin.ModelAdmin):
    list_display  = ['id', 'empleado', 'fecha', 'estado', 'hora_entrada', 'hora_salida']
    list_filter   = ['estado']
    search_fields = ['empleado__nombres', 'empleado__apellidos']


@admin.register(Permiso)
class PermisoAdmin(admin.ModelAdmin):
    list_display  = ['id', 'empleado', 'tipo_permiso', 'fecha_inicio', 'fecha_fin', 'estado']
    list_filter   = ['tipo_permiso', 'estado']
    search_fields = ['empleado__nombres', 'empleado__apellidos']
