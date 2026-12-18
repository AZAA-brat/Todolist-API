from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularSwaggerView, SpectacularAPIView
from django.views.generic.base import RedirectView


urlpatterns = [
    path("", RedirectView.as_view(pattern_name="swagger", permanent=False)),
    path('admin/', admin.site.urls),
    path('api/auth/', include("users.urls")),
    path('api/', include("tasks.urls")),
    path("api/schema/", SpectacularAPIView.as_view(),name="schema"),
    path("api/docs/",SpectacularSwaggerView.as_view(url_name="schema"),name="swagger")
]
