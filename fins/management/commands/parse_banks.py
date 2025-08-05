from django.core.management.base import BaseCommand
from fins.parsers.parse_banks import parse_banks_from_govkz

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        parse_banks_from_govkz()
        self.stdout.write(self.style.SUCCESS("✅ Банки успешно загружены"))