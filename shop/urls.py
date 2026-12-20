from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.http import HttpResponse
from django.urls import path, include
from product.sitemaps import StaticPagesSitemap, ProductSitemap, CategorySitemap

sitemaps = {
    'pages': StaticPagesSitemap,
    'products': ProductSitemap,
    'categories': CategorySitemap,
}

def robots_txt(request):
    domain = request.build_absolute_uri('/')[:-1]
    lines = [
        'User-agent: *',
        'Allow: /',
        'Disallow: /admin/',
        'Disallow: /cart/',
        'Disallow: /cart_add/',
        'Disallow: /cart_delete/',
        'Disallow: /cart_update/',
        'Disallow: /signup/',
        'Disallow: /login/',
        'Disallow: /logout/',
        'Disallow: /no_login/',
        f'Sitemap: {domain}/sitemap.xml',
    ]
    return HttpResponse('\n'.join(lines) + '\n', content_type='text/plain; charset=utf-8')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('robots.txt', robots_txt, name='robots_txt'),
    path('', include('product.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
