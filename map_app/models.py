from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone
from datetime import timedelta


def get_default_maintenance_date():
    return timezone.now().date()


class PowerLine(models.Model):
    
    VOLTAGE_110 = 110
    VOLTAGE_220 = 220
    VOLTAGE_330 = 330
    VOLTAGE_500 = 500
    VOLTAGE_750 = 750
    
    VOLTAGE_CHOICES = [
        (VOLTAGE_110, '110 кВ'),
        (VOLTAGE_220, '220 кВ'),
        (VOLTAGE_330, '330 кВ'),
        (VOLTAGE_500, '500 кВ'),
        (VOLTAGE_750, '750 кВ'),
    ]
    
    CONDITION_EXCELLENT = 'excellent'
    CONDITION_GOOD = 'good'
    CONDITION_SATISFACTORY = 'satisfactory'
    CONDITION_POOR = 'poor'
    CONDITION_CRITICAL = 'critical'
    
    CONDITION_CHOICES = [
        (CONDITION_EXCELLENT, 'Отличное'),
        (CONDITION_GOOD, 'Хорошее'),
        (CONDITION_SATISFACTORY, 'Удовлетворительное'),
        (CONDITION_POOR, 'Плохое'),
        (CONDITION_CRITICAL, 'Критическое'),
    ]
    
    name = models.CharField(
        max_length=200,
        verbose_name='Название линии',
        db_index=True
    )
    voltage = models.IntegerField(
        choices=VOLTAGE_CHOICES,
        verbose_name='Напряжение',
        validators=[MinValueValidator(110), MaxValueValidator(750)]
    )
    condition = models.CharField(
        max_length=20,
        choices=CONDITION_CHOICES,
        verbose_name='Техническое состояние',
        default=CONDITION_SATISFACTORY
    )
    last_maintenance = models.DateField(
        verbose_name='Дата последнего обслуживания',
        default=get_default_maintenance_date
    )
    
    start_lat = models.FloatField(
        verbose_name='Широта начала',
        validators=[MinValueValidator(-90), MaxValueValidator(90)]
    )
    start_lon = models.FloatField(
        verbose_name='Долгота начала',
        validators=[MinValueValidator(-180), MaxValueValidator(180)]
    )
    
    end_lat = models.FloatField(
        verbose_name='Широта конца',
        validators=[MinValueValidator(-90), MaxValueValidator(90)]
    )
    end_lon = models.FloatField(
        verbose_name='Долгота конца',
        validators=[MinValueValidator(-180), MaxValueValidator(180)]
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания',
        db_index=True
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата обновления'
    )
    
    class Meta:
        verbose_name = 'Линия электропередачи'
        verbose_name_plural = 'Линии электропередачи'
        ordering = ['name']
        indexes = [
            models.Index(fields=['voltage', 'condition']),
            models.Index(fields=['last_maintenance']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.get_voltage_display()})"
    
    def get_maintenance_days_ago(self):
        return (timezone.now().date() - self.last_maintenance).days
    
    def is_maintenance_due(self, days_threshold=365):
        return self.get_maintenance_days_ago() > days_threshold
    
    def get_start_coordinates(self):
        return [self.start_lat, self.start_lon]
    
    def get_end_coordinates(self):
        return [self.end_lat, self.end_lon]
    
    def get_center_coordinates(self):
        return [
            (self.start_lat + self.end_lat) / 2,
            (self.start_lon + self.end_lon) / 2
        ]

