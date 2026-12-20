from django import forms


class OrderForm(forms.Form):

    first_name = forms.CharField(
        label='نام',
        max_length=100
    )

    last_name = forms.CharField(
        label='نام خانوادگی',
        max_length=100
    )

    address = forms.CharField(
        label='آدرس',
        max_length=300,
        widget=forms.Textarea
    )

    province = forms.CharField(
        label='استان',
        max_length=100
    )

    city = forms.CharField(
        label='شهر',
        max_length=100
    )

    postal_code = forms.CharField(
        label='کد پستی',
        max_length=10
    )

    phone = forms.CharField(
        label='شماره موبایل',
        max_length=15
    )