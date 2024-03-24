from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

from authentication import urls as auth_urls
from joinup import VERSION

urlpatterns: list = [
    path(f'api/v{VERSION}/', include(auth_urls), name='authentication'),
    path('admin/', admin.site.urls),
]

# Include OIDC system in URLs (see joinuo/settings/pro.py) config
if not settings.DEBUG:
    from mozilla_django_oidc import urls as oidc_urls
    urlpatterns += [
        path('oidc/', include(oidc_urls)),
    ]


urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
