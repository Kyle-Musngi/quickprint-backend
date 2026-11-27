from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.db import connection
from django.http import JsonResponse
from django.views.generic import RedirectView
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.reverse import reverse


def health_check(request):
    """Lightweight health check verifying database connectivity."""
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
        return JsonResponse({"status": "ok", "database": "connected"})
    except Exception:
        return JsonResponse({"status": "error", "database": "unavailable"}, status=503)


@api_view(['GET'])
@permission_classes([AllowAny])
def api_root(request, format=None):
    """Django REST Framework API Root."""
    return Response({
        'name': 'Univ Quick Print (UQP) API',
        'version': 'v1',
        'health': reverse('health-check', request=request, format=format),
        'shops': request.build_absolute_uri('/api/v1/shops/'),
        'auth_login': request.build_absolute_uri('/api/v1/auth/login/'),
        'auth_register': request.build_absolute_uri('/api/v1/auth/register/'),
        'orders': request.build_absolute_uri('/api/v1/orders/'),
        'payments': request.build_absolute_uri('/api/v1/payments/'),
        'notifications': request.build_absolute_uri('/api/v1/notifications/'),
    })


urlpatterns = [
    path('', RedirectView.as_view(pattern_name='api-root', permanent=False), name='root-redirect'),
    path('admin/', admin.site.urls),
    path('api/', api_root, name='api-root'),
    path('api/v1/', api_root, name='api-v1-root'),
    path('api/v1/health/', health_check, name='health-check'),
    path('api/v1/auth/', include('apps.accounts.urls')),
    path('api/v1/shops/', include('apps.shops.urls')),
    path('api/v1/printing/', include('apps.printing.urls')),
    path('api/v1/orders/', include('apps.orders.urls')),
    path('api/v1/payments/', include('apps.payments.urls')),
    path('api/v1/notifications/', include('apps.notifications.urls')),
    path('api/v1/analytics/', include('apps.analytics.urls')),
    path('api/v1/support/', include('apps.support.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
