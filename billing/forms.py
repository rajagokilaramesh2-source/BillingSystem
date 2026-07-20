from django import forms


class BillingForm(forms.Form):
    customer_email = forms.EmailField(
        label="Customer Email",
        widget=forms.EmailInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter Customer Email"
            }
        )
    )

    paid_amount = forms.FloatField(
        label="Paid Amount",
        widget=forms.NumberInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter Paid Amount"
            }
        )
    )