from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from portfolios.models import Education, Portfolio, PortfolioSection

User = get_user_model()


class ResumeViewsTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            email="resumeuser@example.com",
            password="TestPassword123!",
        )

        self.portfolio = Portfolio.objects.create(
            user=self.user,
            title="My Portfolio",
            slug="resume-user",
            full_name="Resume User",
            professional_title="Python Developer",
        )

    def test_customization_requires_login(self):
        response = self.client.get(
            reverse("resumes:customize")
        )

        self.assertEqual(response.status_code, 302)
        self.assertIn(
            reverse("accounts:login"),
            response.url,
        )

    def test_preview_requires_login(self):
        response = self.client.get(
            reverse("resumes:preview")
        )

        self.assertEqual(response.status_code, 302)
        self.assertIn(
            reverse("accounts:login"),
            response.url,
        )

    def test_pdf_download_requires_login(self):
        response = self.client.get(
            reverse("resumes:download_pdf")
        )

        self.assertEqual(response.status_code, 302)
        self.assertIn(
            reverse("accounts:login"),
            response.url,
        )

    def test_customization_redirects_without_portfolio(self):
        user_without_portfolio = User.objects.create_user(
            email="noportfolio@example.com",
            password="TestPassword123!",
        )

        self.client.force_login(user_without_portfolio)

        response = self.client.get(
            reverse("resumes:customize")
        )

        self.assertRedirects(
            response,
            reverse("portfolios:portfolio_create"),
        )

    def test_theme_and_accent_color_are_saved(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse("resumes:customize"),
            {
                "resume_theme": "modern",
                "accent_color": "#FF5733",
            },
        )

        self.assertRedirects(
            response,
            reverse("resumes:customize"),
        )

        self.portfolio.refresh_from_db()

        self.assertEqual(
            self.portfolio.resume_theme,
            "modern",
        )

        self.assertEqual(
            self.portfolio.accent_color,
            "#FF5733",
        )

    def test_contact_email_and_visibility_are_saved(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse("resumes:customize"),
            {
                "resume_theme": "modern",
                "accent_color": "#2563EB",
                "contact_email": "professional@example.com",
                "show_contact_email": "on",
            },
        )

        self.assertRedirects(
            response,
            reverse("resumes:customize"),
        )

        self.portfolio.refresh_from_db()

        self.assertEqual(
            self.portfolio.contact_email,
            "professional@example.com",
        )

        self.assertTrue(
            self.portfolio.show_contact_email,
        )

    def test_preview_shows_own_portfolio(self):
        self.portfolio.bio = "Learning Django development."
        self.portfolio.save(update_fields=["bio"])

        Education.objects.create(
            portfolio=self.portfolio,
            institution="Virtual University of Pakistan",
            degree="BS Information Technology",
            field_of_study="Information Technology",
            start_date="2021-03-24",
            end_date="2025-03-10",
        )

        self.client.force_login(self.user)

        response = self.client.get(
            reverse("resumes:preview")
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.context["portfolio"],
            self.portfolio,
        )

        self.assertContains(
            response,
            "Learning Django development.",
        )

        self.assertContains(
            response,
            "BS Information Technology",
        )

        self.assertContains(
            response,
            "Virtual University of Pakistan",
        )

    def test_preview_shows_professional_email_when_enabled(self):
        self.portfolio.contact_email = "professional@example.com"
        self.portfolio.show_contact_email = True
        self.portfolio.save(
            update_fields=[
                "contact_email",
                "show_contact_email",
            ]
        )

        self.client.force_login(self.user)

        response = self.client.get(
            reverse("resumes:preview")
        )

        self.assertEqual(response.status_code, 200)

        self.assertContains(
            response,
            "professional@example.com",
        )

    def test_preview_hides_professional_email_when_disabled(self):
        self.portfolio.contact_email = "professional@example.com"
        self.portfolio.show_contact_email = False
        self.portfolio.save(
            update_fields=[
                "contact_email",
                "show_contact_email",
            ]
        )

        self.client.force_login(self.user)

        response = self.client.get(
            reverse("resumes:preview")
        )

        self.assertEqual(response.status_code, 200)

        self.assertNotContains(
            response,
            "professional@example.com",
        )

        self.assertNotContains(
            response,
            "resumeuser@example.com",
        )

    def test_preview_hides_contact_email_when_contact_section_hidden(self):
        self.portfolio.contact_email = "professional@example.com"
        self.portfolio.show_contact_email = True
        self.portfolio.save(
            update_fields=[
                "contact_email",
                "show_contact_email",
            ]
        )

        contact_section = PortfolioSection.objects.get(
            portfolio=self.portfolio,
            section_type="contact",
        )

        contact_section.is_visible = False
        contact_section.save(update_fields=["is_visible"])

        self.client.force_login(self.user)

        response = self.client.get(
            reverse("resumes:preview")
        )

        self.assertEqual(response.status_code, 200)

        self.assertNotContains(
            response,
            "professional@example.com",
        )

    def test_pdf_download_returns_pdf_attachment(self):
        self.client.force_login(self.user)

        response = self.client.get(
            reverse("resumes:download_pdf")
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response["Content-Type"],
            "application/pdf",
        )

        self.assertTrue(
            response.content.startswith(b"%PDF")
        )

        self.assertIn(
            'attachment; filename="resume-user-resume.pdf"',
            response["Content-Disposition"],
        )