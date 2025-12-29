# Generated manually

from django.db import migrations, models
import django.core.validators
import django.utils.timezone


def get_default_maintenance_date():
    """Возвращает текущую дату для поля last_maintenance"""
    return django.utils.timezone.now().date()


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='PowerLine',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(db_index=True, max_length=200, verbose_name='Название линии')),
                ('voltage', models.IntegerField(choices=[(110, '110 кВ'), (220, '220 кВ'), (330, '330 кВ'), (500, '500 кВ'), (750, '750 кВ')], validators=[django.core.validators.MinValueValidator(110), django.core.validators.MaxValueValidator(750)], verbose_name='Напряжение')),
                ('condition', models.CharField(choices=[('excellent', 'Отличное'), ('good', 'Хорошее'), ('satisfactory', 'Удовлетворительное'), ('poor', 'Плохое'), ('critical', 'Критическое')], default='satisfactory', max_length=20, verbose_name='Техническое состояние')),
                ('last_maintenance', models.DateField(default=get_default_maintenance_date, verbose_name='Дата последнего обслуживания')),
                ('start_lat', models.FloatField(validators=[django.core.validators.MinValueValidator(-90), django.core.validators.MaxValueValidator(90)], verbose_name='Широта начала')),
                ('start_lon', models.FloatField(validators=[django.core.validators.MinValueValidator(-180), django.core.validators.MaxValueValidator(180)], verbose_name='Долгота начала')),
                ('end_lat', models.FloatField(validators=[django.core.validators.MinValueValidator(-90), django.core.validators.MaxValueValidator(90)], verbose_name='Широта конца')),
                ('end_lon', models.FloatField(validators=[django.core.validators.MinValueValidator(-180), django.core.validators.MaxValueValidator(180)], verbose_name='Долгота конца')),
                ('created_at', models.DateTimeField(auto_now_add=True, db_index=True, verbose_name='Дата создания')),
                ('updated_at', models.DateTimeField(auto_now=True, verbose_name='Дата обновления')),
            ],
            options={
                'verbose_name': 'Линия электропередачи',
                'verbose_name_plural': 'Линии электропередачи',
                'ordering': ['name'],
            },
        ),
        migrations.AddIndex(
            model_name='powerline',
            index=models.Index(fields=['voltage', 'condition'], name='map_app_pow_voltage_123456_idx'),
        ),
        migrations.AddIndex(
            model_name='powerline',
            index=models.Index(fields=['last_maintenance'], name='map_app_pow_last_ma_123456_idx'),
        ),
    ]

