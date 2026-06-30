from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from transgram.documents.api.views import DocumentsViewset

router = DefaultRouter()
router.register("documents", DocumentsViewset, basename="documents")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("transgram.web.urls")),
    path("accounts/", include("transgram.accounts.urls")),
    path("documents/", include("transgram.documents.urls")),
    path("contact/", include("transgram.contact.urls")),
    path("api/accounts/", include("transgram.accounts.api.urls")),
    path("apidocs/", include(router.urls)),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
