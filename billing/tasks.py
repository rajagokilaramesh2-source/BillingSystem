from background_task import background
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string

from .models import Purchase


@background(schedule=5)
def send_invoice_email(purchase_id):
    """
    Sends the invoice email asynchronously.
    """

    try:
        purchase = Purchase.objects.get(id=purchase_id)

    except Purchase.DoesNotExist:
        return

    subject = f"Invoice #{purchase.id}"

    recipient = purchase.customer.email

    items = purchase.items.all()

    html_message = render_to_string(
        "email_invoice.html",
        {
            "purchase": purchase,
            "items": items,
        },
    )

    email = EmailMultiAlternatives(
        subject=subject,
        body="Please view this email in HTML format.",
        from_email="billing@example.com",
        to=[recipient],
    )

    email.attach_alternative(html_message, "text/html")

    email.send()