from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularSwaggerView, SpectacularAPIView
from drf_spectacular.utils import extend_schema
from django.views.generic.base import RedirectView

@extend_schema(
    summary="OpenAPI schema",
    description="Machine-readable API description. Give this file to AI when building the frontend.",
)
class DescribedSchemaView(SpectacularAPIView):
    pass

urlpatterns = [
    path("", RedirectView.as_view(pattern_name="swagger", permanent=False)),
    path('admin/', admin.site.urls),
    path('api/auth/', include("users.urls")),
    path('api/', include("tasks.urls")),
    path("api/schema/", DescribedSchemaView.as_view(),name="schema"),
    path("api/docs/",SpectacularSwaggerView.as_view(url_name="schema"),name="swagger")
]
