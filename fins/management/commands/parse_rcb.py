from django.core.management.base import BaseCommand
from fins.parsers.rcb import parse_rcb_from_govkz

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        parse_rcb_from_govkz()
        self.stdout.write(self.style.SUCCESS("✅ РЦБ успешно загружены"))