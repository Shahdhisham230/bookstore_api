from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from django.conf import settings
from django.conf.urls.static import static

from books.views import create_order


def home(request):
    return JsonResponse({"message": "Bookstore API is running!"})


urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),

    # books endpoints
    path('api/', include('books.urls')),

    # orders endpoint
    path('api/orders/', create_order),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
