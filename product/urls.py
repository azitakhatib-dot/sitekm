from django.urls import path
from .views import index, product, category, signup, login_user, logout_user, cart_summary, cart_add, cart_delete, \
    cart_update, checkout, verify, no_login, category_de, add_to_cart

urlpatterns = [
    path('', index, name='index'),
    path('product/<int:pk>/', product, name='product'),
    path('category/', category, name='category'),
    path('signup/', signup, name='signup'),
    path('login/', login_user, name='login'),
    path('logout/', logout_user, name='logout'),
    path('cart/', cart_summary, name='cart_summary'),
    path('cart_add/', cart_add, name='cart_add'),
    path('cart_delete/<str:product_id>/', cart_delete, name='cart_delete'),
    path('cart_update/', cart_update, name='cart_update'),
    path('cart/checkout/', checkout, name='checkout'),
    path('verify/', verify, name='verify'),
    path('no_login/', no_login, name='no_login'),
    path('category_de/<int:pk>', category_de, name='category_de'),
    path('cart/add/<int:product_id>/', add_to_cart, name='add_to_cart')


]










