from django.db import migrations
from django.db.models import Count
from django.db.models.functions import Lower


def normalize_existing_emails(apps, schema_editor):
    User = apps.get_model("accounts", "CustomUser")
    database = schema_editor.connection.alias
    users = User.objects.using(database)

    duplicate_groups = (
        users.annotate(normalized_email=Lower("email"))
        .values("normalized_email")
        .annotate(total=Count("pk"))
        .filter(total__gt=1)
    )

    if duplicate_groups.exists():
        collisions = []

        for group in duplicate_groups:
            matching_users = list(
                users.annotate(normalized_email=Lower("email"))
                .filter(normalized_email=group["normalized_email"])
                .values_list("id", "email")
            )
            collisions.append(matching_users)

        raise RuntimeError(
            "Cannot normalize user emails because case-insensitive "
            f"duplicates exist: {collisions}. Resolve these accounts "
            "before retrying the migration."
        )

    users.update(email=Lower("email"))


class Migration(migrations.Migration):

    dependencies = [
        ("accounts", "0003_alter_customuser_options_and_more"),
    ]

    operations = [
        migrations.RunPython(
            normalize_existing_emails,
            migrations.RunPython.noop,
        ),
    ]