from rest_framework import serializers

from .models import Project


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ("id", "title", "status", "documents", "created_at", "updated_at")
        read_only_fields = ("id", "created_at", "updated_at")

    def validate_title(self, value: str) -> str:
        cleaned = value.strip()
        if len(cleaned) < 3:
            raise serializers.ValidationError("Название должно содержать минимум 3 символа.")
        return cleaned

    def validate_documents(self, value):
        if not isinstance(value, list):
            raise serializers.ValidationError("Поле documents должно быть списком строк.")
        for item in value:
            if not isinstance(item, str) or not item.strip():
                raise serializers.ValidationError("Каждый документ должен быть непустой строкой.")
            if len(item) > 500:
                raise serializers.ValidationError("Длина строки документа не должна превышать 500 символов.")
        return value
