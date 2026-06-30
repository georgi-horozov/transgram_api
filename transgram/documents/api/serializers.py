from rest_framework import serializers

from transgram.documents.models import Document


class DocumentSerializes(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = ["id", "reference", "invoice", "cmr", "additional_document"]
