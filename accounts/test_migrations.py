from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password
from django.db import connection
from django.db.migrations.executor import MigrationExecutor
from django.test import TransactionTestCase
from django.urls import reverse


class ExistingUserEmailMigrationTests(TransactionTestCase):
    """Test email normalization when upgrading existing databases."""

    migrate_from = ("accounts", "0002_alter_customuser_id")
    migrate_to = ("accounts", "0004_normalize_existing_user_emails")

    def setUp(self):
        super().setUp()

        executor = MigrationExecutor(connection)
        executor.migrate([self.migrate_from])

        old_apps = executor.loader.project_state(
            [self.migrate_from]
        ).apps

        self.OldUser = old_apps.get_model(
            "accounts",
            "CustomUser",
        )

    def tearDown(self):
        executor = MigrationExecutor(connection)
        executor.migrate([self.migrate_to])
        super().tearDown()

    def create_old_user(self, email):
        return self.OldUser.objects.create(
            email=email,
            password=make_password("TestPassword123!"),
        )

    def test_upgrade_normalizes_existing_mixed_case_email(self):
        self.create_old_user("MixedCase@Example.com")

        executor = MigrationExecutor(connection)
        executor.migrate([self.migrate_to])

        User = get_user_model()

        user = User.objects.get(
            email="mixedcase@example.com"
        )

        self.assertEqual(user.email, "mixedcase@example.com")

        response = self.client.post(
            reverse("accounts:login"),
            {
                "username": "MIXEDCASE@EXAMPLE.COM",
                "password": "TestPassword123!",
            },
        )

        self.assertRedirects(
            response,
            reverse("accounts:dashboard"),
        )

    def test_upgrade_detects_case_insensitive_duplicate_emails(self):
        self.create_old_user("Existing@Example.com")
        self.create_old_user("existing@example.com")

        executor = MigrationExecutor(connection)

        try:
            with self.assertRaisesMessage(
                RuntimeError,
                "case-insensitive duplicates exist",
            ):
                executor.migrate([self.migrate_to])

            # Failed migration must not modify either account.
            self.assertTrue(
                self.OldUser.objects.filter(
                    email="Existing@Example.com"
                ).exists()
            )

            self.assertTrue(
                self.OldUser.objects.filter(
                    email="existing@example.com"
                ).exists()
            )

        finally:
            # Resolve the test collision so migrations can complete.
            self.OldUser.objects.filter(
                email="existing@example.com"
            ).update(
                email="resolved@example.com"
            )

            MigrationExecutor(connection).migrate(
                [self.migrate_to]
            )

        User = get_user_model()

        self.assertTrue(
            User.objects.filter(
                email="existing@example.com"
            ).exists()
        )

        self.assertTrue(
            User.objects.filter(
                email="resolved@example.com"
            ).exists()
        )
