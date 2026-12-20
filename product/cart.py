
from .models import Product


class Cart:

    def __init__(self, request):
        self.session = request.session

        cart = self.session.get('cart')

        if not cart:
            cart = self.session['cart'] = {}

        self.cart = cart

    def add(self, product, quantity=1):
        product_id = str(product.id)

        if product_id not in self.cart:
            self.cart[product_id] = {
                'quantity': quantity,
                'price': product.price
            }
        else:
            self.cart[product_id]['quantity'] += quantity

        self.save()

    def save(self):
        self.session['cart'] = self.cart
        self.session.modified = True

    def delete(self, product_id):
        product_id = str(product_id)

        self.cart.pop(product_id, None)

        self.save()

    def update(self, product_id, quantity):
        product_id = str(product_id)

        if product_id in self.cart:
            self.cart[product_id]['quantity'] = quantity
            self.save()

    def __iter__(self):
        for product_id in self.cart:
            self.cart[product_id]['product'] = Product.objects.get(
                id=product_id
            )

        for item in self.cart.values():
            yield item

    def get_total_price(self):
        return sum(
            item['price'] * item['quantity']
            for item in self.cart.values()
        )
