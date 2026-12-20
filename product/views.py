from .forms import OrderForm
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
import requests
from decimal import Decimal
from django.conf import settings
from .cart import *
from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Category, Order,Cart
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm,UserCreationForm
from django.contrib.auth import authenticate,login,logout
def index(request):
    products = Product.objects.all()
    return render(request, 'index.html', {'p': products})
def product(request, pk):
    p = Product.objects.all()
    product = Product.objects.get(pk=pk)
    return render(request, 'product.html', {'pro': product,'p':p})
def category(request):
    categories = Category.objects.all()
    return render(request, 'category.html', {'c': categories})
def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "اکانت شما ساخته شد")
            return redirect('index')
        else:
            form = UserCreationForm()
            messages.success(request, "یوزرنیم یا پسورد را دوباره وارد کنید")
            return render(request, 'signup.html', {'form': form})
    else:
        return render(request, 'signup.html')
def login_user(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('index')
        else:
            form = AuthenticationForm(request)
            return render(request, 'login.html' ,{'form': form})
    else:
        return render(request, 'login.html')

def logout_user(request):
    logout(request)
    messages.success(request, "با موفقیت از حساب خود خارج شدید")
    return redirect('index')


@login_required(login_url='no_login')
def cart_summary(request):
    cart, created = Cart.objects.get_or_create(
        user=request.user
    )

    items = []
    total = 0

    products_data = cart.products or {}

    # پیدا کردن محصولات موجود در دیتابیس
    products = Product.objects.filter(
        id__in=products_data.keys()
    )

    products_dict = {
        str(product.id): product
        for product in products
    }

    # حذف شناسه محصولات ناموجود
    valid_products = {}

    for product_id, quantity in products_data.items():

        product = products_dict.get(str(product_id))

        if product is None:
            continue

        quantity = int(quantity)

        if quantity <= 0:
            continue

        valid_products[str(product_id)] = quantity

        subtotal = product.price * quantity
        total += subtotal

        items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal,
        })

    # ذخیره سبد خرید اصلاح‌شده
    if valid_products != products_data:
        cart.products = valid_products
        cart.save()

    cart_count = sum(valid_products.values())

    return render(request, 'cart.html', {
        'cart': cart,
        'items': items,
        'total': total,
        'cart_count': cart_count,
    })

@login_required(login_url='no_login')
@require_POST
def cart_add(request):
    product_id = request.POST.get('product_id')
    quantity = int(request.POST.get('quantity', 1))

    product = get_object_or_404(Product, id=product_id)

    cart, created = Cart.objects.get_or_create(
        user=request.user
    )

    product_id = str(product.id)

    cart.products[product_id] = (
        cart.products.get(product_id, 0) + quantity
    )

    cart.save()

    return redirect('cart_summary')

@login_required(login_url='no_login')
@require_POST
@login_required
def cart_delete(request, product_id):

    cart = get_object_or_404(
        Cart,
        user=request.user
    )

    product_id = str(product_id)

    if product_id in cart.products:
        del cart.products[product_id]
        cart.save()

    return redirect('cart_summary')

@login_required(login_url='no_login')
@require_POST
def cart_update(request):

    product_id = request.POST.get('product_id')
    quantity = request.POST.get('quantity')

    cart = get_object_or_404(
        Cart,
        user=request.user
    )

    product_id = str(product_id)

    if product_id in cart.products:
        try:
            quantity = int(quantity)

            if quantity > 0:
                cart.products[product_id] = quantity
            else:
                del cart.products[product_id]

            cart.save()

        except (ValueError, TypeError):
            pass

    return redirect('cart_summary')

@login_required(login_url='no_login')
def checkout(request):

    cart, created = Cart.objects.get_or_create(
        user=request.user
    )

    items = []
    total = Decimal('0')

    for product_id, quantity in cart.products.items():

        product = get_object_or_404(
            Product,
            id=product_id
        )

        subtotal = Decimal(str(product.price)) * Decimal(str(quantity))
        total += subtotal

        items.append({
            'product': product,
            'quantity': quantity,
            'price': product.price,
            'subtotal': subtotal,
        })

    if not items:
        messages.error(request, 'سبد خرید شما خالی است.')
        return redirect('cart_summary')

    if request.method == 'POST':

        form = OrderForm(request.POST)

        if form.is_valid():

            data = form.cleaned_data

            products = []

            for item in items:
                products.append({
                    'product_id': item['product'].id,
                    'name': item['product'].name,
                    'quantity': item['quantity'],
                    'price': str(item['price']),
                })

            # ثبت سفارش
            order = Order.objects.create(
                name=data['first_name'],
                last_name=data['last_name'],
                address=data['address'],
                ostan=data['province'],
                city=data['city'],
                postal_code=data['postal_code'],
                phone=data['phone'],
                products=products,
                total_price=total
            )

            # مبلغ پرداخت
            amount = int(total)

            # اطلاعات درخواست زرین پال
            payment_data = {
                'merchant_id': settings.ZARINPAL_MERCHANT_ID,
                'amount': amount,
                'currency': 'IRT',
                'description': f'سفارش شماره {order.id} از VISION STORE',
                'callback_url': request.build_absolute_uri('/verify/'),
                'metadata': {
                    'mobile': data['phone'],
                    'order_id': str(order.id)
                }
            }

            try:

                response = requests.post(
                    'https://payment.zarinpal.com/pg/v4/payment/request.json',
                    json=payment_data,
                    timeout=30
                )

                print('ZARINPAL STATUS:', response.status_code)
                print('ZARINPAL RESPONSE:', response.text)

                response.raise_for_status()

                result = response.json()

                code = result.get('data', {}).get('code')

                if code is not None and int(code) == 100:

                    authority = result['data']['authority']

                    order.authority = authority
                    order.save(update_fields=['authority'])

                    payment_url = (
                        'https://payment.zarinpal.com/pg/v4/payment/request.json'
                        + authority
                    )

                    return redirect(payment_url)

                else:

                    print('ZARINPAL API ERROR:', result)

                    messages.error(
                        request,
                        'درخواست پرداخت ناموفق بود. جزئیات خطا در ترمینال موجود است.'
                    )
                    order.delete()

            except requests.Timeout:

                print('ZARINPAL ERROR: TIMEOUT')

                messages.error(
                    request,
                    'زمان اتصال به درگاه به پایان رسید.'
                )
                order.delete()

            except requests.ConnectionError as e:

                print('ZARINPAL CONNECTION ERROR:', str(e))

                messages.error(
                    request,
                    'اتصال به زرین پال برقرار نشد.'
                )
                order.delete()

            except requests.RequestException as e:

                print('ZARINPAL REQUEST ERROR:', str(e))

                messages.error(
                    request,
                    'خطا در ارسال درخواست به درگاه.'
                )
                order.delete()

            except (ValueError, KeyError) as e:

                print('ZARINPAL RESPONSE ERROR:', str(e))

                messages.error(
                    request,
                    'پاسخ دریافتی از درگاه معتبر نیست.'
                )
                order.delete()

    else:
        form = OrderForm()

    return render(request, 'checkout.html', {
        'items': items,
        'total': total,
        'form': form
    })


def verify(request):

    authority = request.GET.get('Authority')
    status = request.GET.get('Status')

    if status != 'OK' or not authority:

        messages.error(
            request,
            'پرداخت لغو شد یا ناموفق بود.'
        )

        return redirect('cart_summary')

    try:

        order = Order.objects.get(authority=authority)

    except Order.DoesNotExist:

        messages.error(
            request,
            'سفارش مورد نظر پیدا نشد.'
        )

        return redirect('index')

    # جلوگیری از ثبت مجدد پرداخت
    if order.ref_id:

        messages.success(
            request,
            'این سفارش قبلاً پرداخت شده است.'
        )

        return redirect('index')

    amount = int(Decimal(str(order.total_price)))

    verify_data = {
        'merchant_id': settings.ZARINPAL_MERCHANT_ID,
        'amount': amount,
        'authority': authority
    }

    try:

        response = requests.post(
            'https://payment.zarinpal.com/pg/v4/payment/verify.json',
            json=verify_data,
            timeout=30
        )

        print('VERIFY STATUS:', response.status_code)
        print('VERIFY RESPONSE:', response.text)

        response.raise_for_status()

        result = response.json()

        code = result.get('data', {}).get('code')

        if code is not None and int(code) in [100, 101]:

            ref_id = result['data'].get('ref_id')

            if not ref_id:
                raise ValueError('Reference ID not found')

            order.ref_id = ref_id
            order.save(update_fields=['ref_id'])

            # خالی کردن سبد خرید دیتابیسی
            cart = Cart.objects.filter(
                user=request.user
            ).first()

            if cart:
                cart.products = {}
                cart.save()

            messages.success(
                request,
                'پرداخت با موفقیت انجام شد.'
            )

            return redirect('index')

        else:

            print('VERIFY API ERROR:', result)

            messages.error(
                request,
                'پرداخت توسط زرین پال تأیید نشد.'
            )

    except requests.RequestException as e:

        print('VERIFY CONNECTION ERROR:', str(e))

        messages.error(
            request,
            'خطا در ارتباط با زرین پال هنگام تأیید پرداخت.'
        )

    except (ValueError, KeyError) as e:

        print('VERIFY RESPONSE ERROR:', str(e))

        messages.error(
            request,
            'پاسخ تأیید پرداخت معتبر نیست.'
        )

    return redirect('cart_summary')

def no_login(request):
    return render(request, 'no_login.html')
def category_de(request, pk):
    c = Category.objects.get(pk = pk)
    products = Product.objects.filter(category = c)
    return render(request, 'category_de.html', {
        'c': c,
        'category': c,
        'products': products,
        'p': products
    })

def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    cart, created = Cart.objects.get_or_create(
        user=request.user
    )

    product_id = str(product.id)

    cart.products[product_id] = (
        cart.products.get(product_id, 0) + 1
    )

    cart.save()

    return redirect('cart')