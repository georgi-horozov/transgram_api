from rest_framework import viewsets
from rest_framework.permissions import IsAdminUser

from transgram.documents.models import Document

from .serializers import DocumentSerializes


class DocumentsViewset(viewsets.ModelViewSet):
    serializer_class = DocumentSerializes
    permission_classes = [IsAdminUser]

    def get_queryset(self):
        return Document.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
