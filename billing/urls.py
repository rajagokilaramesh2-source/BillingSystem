from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("generate-bill/", views.generate_bill, name="generate_bill"),
    path("purchase-history/", views.purchase_history, name="purchase_history"),
    path("purchase/<int:purchase_id>/", views.purchase_detail, name="purchase_detail"),
]