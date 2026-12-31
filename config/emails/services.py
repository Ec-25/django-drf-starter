from django.conf import settings
from django.core.mail import EmailMultiAlternatives, send_mail
from django.template.loader import render_to_string


def send_email(
    subject,
    message,
    recipient_list,
    *,
    from_email=None,
    fail_silently=False,
):
    return send_mail(
        subject=subject,
        message=message,
        from_email=from_email or settings.DEFAULT_FROM_EMAIL,
        recipient_list=recipient_list,
        fail_silently=fail_silently,
    )


def send_templated_email(
    subject,
    html_template_name,
    text_template_name,
    context,
    recipient_list,
    *,
    from_email=None,
    fail_silently=False,
):
    text_message = render_to_string(text_template_name, context)
    html_message = render_to_string(html_template_name, context)

    email = EmailMultiAlternatives(
        subject=subject,
        body=text_message,
        from_email=from_email or settings.DEFAULT_FROM_EMAIL,
        to=recipient_list,
    )

    email.attach_alternative(html_message, "text/html")

    return email.send(fail_silently=fail_silently)
