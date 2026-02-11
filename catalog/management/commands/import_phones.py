import csv
from django.core.management.base import BaseCommand
from catalog.models import Phone

class Command(BaseCommand):
    help = "Import phones from phones.csv"

    def handle(self, *args, **options):
        with open('phones.csv', encoding='utf-8') as file:
            reader = csv.reader(file, delimiter=';')
            next(reader)  # пропускаем заголовок
            for row in reader:
                Phone.objects.create(
                    id=int(row[0]),
                    name=row[1],
                    image=row[2],
                    price=int(row[3]),
                    release_date=row[4],
                    lte_exists=row[5] == 'True'
                )
        self.stdout.write(self.style.SUCCESS('Import completed'))
