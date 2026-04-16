from django.contrib.auth.models import Group, Permission
from django.core.management import BaseCommand


class Command(BaseCommand):
    help = "Создает группу менеджеров и назначает права"

    def handle(self, *args, **options):
        group, created = Group.objects.get_or_create(name="managers")

        perms_to_add = [
            "can_view_all_newsletters",
            "can_disable_newsletter",
            "can_view_all_subscribers",
            "can_view_all_users",
            "can_view_all_messages",
            "can_block_user",
        ]

        for perm_code in perms_to_add:
            try:
                permission = Permission.objects.get(codename=perm_code)
                group.permissions.add(permission)
                self.stdout.write(self.style.SUCCESS(f"Право {perm_code} добавлено"))
            except Permission.DoesNotExist:
                self.stdout.write(self.style.WARNING(f"Право {perm_code} не найдено"))

        group.save()
        self.stdout.write(self.style.SUCCESS("Группа managers успешно настроена"))
