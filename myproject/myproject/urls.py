from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns


urlpatterns = i18n_patterns(
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='/api/', permanent=False), name='root'),
    path('api/', include('courses.urls')),
) + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

