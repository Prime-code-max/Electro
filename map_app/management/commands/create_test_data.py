from django.core.management.base import BaseCommand
from django.utils import timezone
from map_app.models import PowerLine
from datetime import timedelta


class Command(BaseCommand):
    help = 'Создает тестовые данные для линий электропередачи'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Очистить существующие данные перед созданием',
        )

    def handle(self, *args, **options):
        if options['clear']:
            count = PowerLine.objects.count()
            PowerLine.objects.all().delete()
            self.stdout.write(
                self.style.WARNING(f'Удалено {count} существующих линий')
            )
        
        test_lines = [
            {
                'name': 'ЛЭП-1 Северная',
                'voltage': PowerLine.VOLTAGE_500,
                'condition': PowerLine.CONDITION_GOOD,
                'last_maintenance': timezone.now().date() - timedelta(days=30),
                'start_lat': 55.7558,
                'start_lon': 37.6173,
                'end_lat': 55.8500,
                'end_lon': 37.7000,
            },
            {
                'name': 'ЛЭП-2 Восточная',
                'voltage': PowerLine.VOLTAGE_220,
                'condition': PowerLine.CONDITION_EXCELLENT,
                'last_maintenance': timezone.now().date() - timedelta(days=15),
                'start_lat': 55.7558,
                'start_lon': 37.6173,
                'end_lat': 55.7500,
                'end_lon': 37.8000,
            },
            {
                'name': 'ЛЭП-3 Западная',
                'voltage': PowerLine.VOLTAGE_330,
                'condition': PowerLine.CONDITION_SATISFACTORY,
                'last_maintenance': timezone.now().date() - timedelta(days=120),
                'start_lat': 55.7558,
                'start_lon': 37.6173,
                'end_lat': 55.7000,
                'end_lon': 37.4000,
            },
            {
                'name': 'ЛЭП-4 Южная',
                'voltage': PowerLine.VOLTAGE_110,
                'condition': PowerLine.CONDITION_POOR,
                'last_maintenance': timezone.now().date() - timedelta(days=200),
                'start_lat': 55.7558,
                'start_lon': 37.6173,
                'end_lat': 55.6500,
                'end_lon': 37.6000,
            },
            {
                'name': 'ЛЭП-5 Кольцевая',
                'voltage': PowerLine.VOLTAGE_750,
                'condition': PowerLine.CONDITION_GOOD,
                'last_maintenance': timezone.now().date() - timedelta(days=45),
                'start_lat': 55.8000,
                'start_lon': 37.5000,
                'end_lat': 55.7000,
                'end_lon': 37.7000,
            },
            {
                'name': 'ЛЭП-6 Соединительная',
                'voltage': PowerLine.VOLTAGE_220,
                'condition': PowerLine.CONDITION_CRITICAL,
                'last_maintenance': timezone.now().date() - timedelta(days=400),
                'start_lat': 55.7500,
                'start_lon': 37.8000,
                'end_lat': 55.8500,
                'end_lon': 37.7000,
            },
        ]
        
        created_count = 0
        for line_data in test_lines:
            line, created = PowerLine.objects.get_or_create(
                name=line_data['name'],
                defaults=line_data
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Создана линия: {line.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Линия уже существует: {line.name}')
                )
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Создано новых линий: {created_count}, '
                f'всего в базе: {PowerLine.objects.count()}'
            )
        )

