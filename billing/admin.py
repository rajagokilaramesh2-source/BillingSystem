from django.contrib import admin
from .models import (
    Product,
    Customer,
    Purchase,
    PurchaseItem,
    Denomination
)


class PurchaseItemInline(admin.TabularInline):
    model = PurchaseItem
    extra = 0
    readonly_fields = (
        "product",
        "quantity",
        "unit_price",
        "tax",
        "total",
    )


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "product_id",
        "name",
        "price",
        "tax_percentage",
        "available_stock",
    )

    search_fields = (
        "product_id",
        "name",
    )

    list_filter = (
        "tax_percentage",
    )


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "email",
    )

    search_fields = (
        "email",
    )


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "customer",
        "purchase_date",
        "subtotal",
        "tax",
        "total",
        "paid_amount",
        "balance",
    )

    search_fields = (
        "customer__email",
    )

    list_filter = (
        "purchase_date",
    )

    inlines = [
        PurchaseItemInline
    ]


@admin.register(PurchaseItem)
class PurchaseItemAdmin(admin.ModelAdmin):

    list_display = (
        "purchase",
        "product",
        "quantity",
        "unit_price",
        "tax",
        "total",
    )


@admin.register(Denomination)
class DenominationAdmin(admin.ModelAdmin):

    list_display = (
        "value",
        "available_count",
    )

    ordering = (
        "-value",
    )