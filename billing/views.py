from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404
from .models import (
    Product,
    Customer,
    Purchase,
    PurchaseItem,
)
from .forms import BillingForm
from .utils import calculate_denominations
from .tasks import send_invoice_email


def home(request):
    form = BillingForm()
    return render(
        request,
        "home.html",
        {
            "form": form
        }
    )


@transaction.atomic
def generate_bill(request):
    if request.method != "POST":
        return redirect("home")

    form = BillingForm(request.POST)
    if not form.is_valid():
        return render(
            request,
            "home.html",
            {
                "form": form
            }
        )

    email = form.cleaned_data["customer_email"]
    paid_amount = form.cleaned_data["paid_amount"]

    product_ids = request.POST.getlist("product_id")
    quantities = request.POST.getlist("quantity")

    customer, created = Customer.objects.get_or_create(email=email)

    subtotal = 0
    total_tax = 0

    purchase = Purchase.objects.create(
        customer=customer,
        paid_amount=paid_amount
    )

    for pid, qty in zip(product_ids, quantities):
        if pid == "" or qty == "":
            continue

        try:
            product = Product.objects.get(product_id=pid)
        except Product.DoesNotExist:
            messages.error(request, f"Product {pid} not found.")
            # Trigger atomic rollback manually by setting the rollback flag
            transaction.set_rollback(True)
            return redirect("home")

        qty = int(qty)
        if qty > product.available_stock:
            messages.error(request, f"Insufficient stock for {product.name}")
            transaction.set_rollback(True)
            return redirect("home")

        amount = product.price * qty
        tax = amount * (product.tax_percentage / 100)
        total = amount + tax

        PurchaseItem.objects.create(
            purchase=purchase,
            product=product,
            quantity=qty,
            unit_price=product.price,
            tax=tax,
            total=total
        )

        product.available_stock -= qty
        product.save()

        subtotal += amount
        total_tax += tax

    grand_total = subtotal + total_tax
    balance = paid_amount - grand_total

    purchase.subtotal = subtotal
    purchase.tax = total_tax
    purchase.total = grand_total
    purchase.balance = balance
    purchase.save()

    # Safely trigger background email task ONLY after the database transaction successfully commits
    transaction.on_commit(lambda: send_invoice_email(purchase.id))

    # Calculate denominations
    denominations, remaining = calculate_denominations(balance)

    context = {
        "purchase": purchase,
        "items": purchase.items.all(),
        "denominations": denominations,
        "remaining": remaining,
    }

    return render(
        request,
        "invoice.html",
        context
    )

def purchase_history(request):

    purchases = None
    email = ""

    if request.method == "POST":

        email = request.POST.get("email")

        purchases = Purchase.objects.filter(
            customer__email=email
        ).order_by("-purchase_date")

    return render(
        request,
        "purchase_history.html",
        {
            "purchases": purchases,
            "email": email
        }
    )


def purchase_detail(request, purchase_id):

    purchase = get_object_or_404(
        Purchase,
        id=purchase_id
    )

    items = purchase.items.all()

    return render(
        request,
        "purchase_detail.html",
        {
            "purchase": purchase,
            "items": items
        }
    )