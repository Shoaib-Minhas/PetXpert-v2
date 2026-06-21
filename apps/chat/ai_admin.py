"""
Admin registration for AI Diagnosis models.
"""
from django.contrib import admin
from .ai_models import AiSession, AiMessage, AiDiagnosis, AiTreatment, AiEmbedding


@admin.register(AiSession)
class AiSessionAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'created_at', 'updated_at')
    list_filter = ('status', 'created_at')
    search_fields = ('user__email', 'pet_name', 'pet_breed')


@admin.register(AiMessage)
class AiMessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'session', 'role', 'created_at')
    list_filter = ('role', 'created_at')


@admin.register(AiDiagnosis)
class AiDiagnosisAdmin(admin.ModelAdmin):
    list_display = ('id', 'session', 'disease', 'confidence', 'created_at')
    list_filter = ('disease', 'created_at')


@admin.register(AiTreatment)
class AiTreatmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'disease', 'pet_type', 'severity')
    list_filter = ('disease', 'severity')
    search_fields = ('disease',)


@admin.register(AiEmbedding)
class AiEmbeddingAdmin(admin.ModelAdmin):
    list_display = ('id', 'source_type', 'created_at')
    list_filter = ('source_type',)
