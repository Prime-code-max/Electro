from rest_framework import serializers
from .models import PowerLine


class PowerLineSerializer(serializers.ModelSerializer):
    
    voltage_display = serializers.CharField(
        source='get_voltage_display',
        read_only=True
    )
    condition_display = serializers.CharField(
        source='get_condition_display',
        read_only=True
    )
    maintenance_days_ago = serializers.IntegerField(
        source='get_maintenance_days_ago',
        read_only=True
    )
    start = serializers.SerializerMethodField()
    end = serializers.SerializerMethodField()
    
    class Meta:
        model = PowerLine
        fields = [
            'id',
            'name',
            'voltage',
            'voltage_display',
            'condition',
            'condition_display',
            'last_maintenance',
            'maintenance_days_ago',
            'start',
            'end',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['created_at', 'updated_at']
    
    def get_start(self, obj):
        return obj.get_start_coordinates()
    
    def get_end(self, obj):
        return obj.get_end_coordinates()

