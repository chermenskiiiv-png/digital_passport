from django.contrib.auth.models import Group
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Создает группы ролей editor и reader."

    def handle(self, *args, **options):
        for role_name in ("editor", "reader"):
            _, created = Group.objects.get_or_create(name=role_name)
            action = "Создана" if created else "Уже существует"
            self.stdout.write(self.style.SUCCESS(f"{action} группа: {role_name}"))
