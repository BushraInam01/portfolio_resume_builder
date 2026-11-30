from django import forms

from portfolios.models import Portfolio


class ResumeCustomizationForm(forms.ModelForm):
    """Form for customizing resume design and contact details."""

    class Meta:
        model = Portfolio

        fields = [
            "resume_theme",
            "accent_color",
            "contact_email",
            "show_contact_email",
        ]

        widgets = {
            "resume_theme": forms.Select(
                attrs={
                    "class": "form-control",
                }
            ),
            "accent_color": forms.TextInput(
                attrs={
                    "type": "color",
                    "class": "form-control color-picker",
                }
            ),
            "contact_email": forms.EmailInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "your professional email@example.com",
                }
            ),
        }

        labels = {
            "resume_theme": "Resume Theme",
            "accent_color": "Accent Color",
            "contact_email": "Professional Contact Email",
            "show_contact_email": "Show Contact Email Publicly",
        }

        help_texts = {
            "resume_theme": "Choose the design style for your resume.",
            "accent_color": "Select the primary color for your resume.",
            "contact_email": (
                "This email is separate from your account login email."
            ),
            "show_contact_email": (
                "When enabled, this email appears on your public portfolio "
                "and resume."
            ),
        }