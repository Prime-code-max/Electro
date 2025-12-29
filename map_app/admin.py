from django.contrib import admin
from django.utils.html import format_html
from .models import PowerLine


@admin.register(PowerLine)
class PowerLineAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'voltage_display',
        'condition_display',
        'last_maintenance',
        'maintenance_status',
        'created_at'
    )
    list_filter = ('voltage', 'condition', 'last_maintenance', 'created_at')
    search_fields = ('name',)
    readonly_fields = ('created_at', 'updated_at', 'maintenance_days_ago')
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'voltage', 'condition')
        }),
        ('Обслуживание', {
            'fields': ('last_maintenance', 'maintenance_days_ago')
        }),
        ('Координаты начала', {
            'fields': ('start_lat', 'start_lon')
        }),
        ('Координаты конца', {
            'fields': ('end_lat', 'end_lon')
        }),
        ('Системная информация', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def voltage_display(self, obj):
        return obj.get_voltage_display()
    voltage_display.short_description = 'Напряжение'
    
    def condition_display(self, obj):
        return obj.get_condition_display()
    condition_display.short_description = 'Состояние'
    
    def maintenance_status(self, obj):
        days = obj.get_maintenance_days_ago()
        if days < 30:
            color = 'green'
        elif days < 90:
            color = 'orange'
        else:
            color = 'red'
        return format_html(
            '<span style="color: {};">{} дней назад</span>',
            color,
            days
        )
    maintenance_status.short_description = 'Статус обслуживания'
    
    def maintenance_days_ago(self, obj):
        return obj.get_maintenance_days_ago()
    maintenance_days_ago.short_description = 'Дней с последнего обслуживания'

