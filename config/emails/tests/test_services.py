from django.core import mail
from django.test import TestCase, override_settings

from config.emails.services import send_email, send_templated_email


@override_settings(
    EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
    DEFAULT_FROM_EMAIL="noreply@example.com",
)
class EmailServiceTests(TestCase):
    def test_send_email(self):
        result = send_email(
            subject="Test email",
            message="Test message",
            recipient_list=["user@example.com"],
        )

        self.assertEqual(result, 1)
        self.assertEqual(len(mail.outbox), 1)

        email = mail.outbox[0]
        self.assertEqual(email.subject, "Test email")
        self.assertEqual(email.body, "Test message")
        self.assertEqual(email.from_email, "noreply@example.com")
        self.assertEqual(email.to, ["user@example.com"])

    def test_send_templated_email(self):
        result = send_templated_email(
            subject="Welcome",
            html_template_name="emails/welcome.html",
            text_template_name="emails/welcome.txt",
            context={"name": "Estudiante"},
            recipient_list=["user@example.com"],
        )

        self.assertEqual(result, 1)
        self.assertEqual(len(mail.outbox), 1)

        email = mail.outbox[0]
        self.assertEqual(email.subject, "Welcome")
        self.assertEqual(email.to, ["user@example.com"])
        self.assertIn("Estudiante", email.body)
        self.assertEqual(len(email.alternatives), 1)
        self.assertIn("Estudiante", email.alternatives[0][0])
        self.assertEqual(email.alternatives[0][1], "text/html")
