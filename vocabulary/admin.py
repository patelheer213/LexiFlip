from django.contrib import admin
from .models import (
    Vocabulary,
    StudyWord,
    UserFavorite,
    StudyFavorite,
    StudyProgress
)


@admin.register(Vocabulary)
class VocabularyAdmin(admin.ModelAdmin):

    list_display = (
        "word",
        "created_at",
    )

    search_fields = (
        "word",
        "meaning",
    )

    ordering = (
        "word",
    )


@admin.register(StudyWord)
class StudyWordAdmin(admin.ModelAdmin):

    list_display = (
        "word",
        "created_at",
    )

    search_fields = (
        "word",
        "meaning",
    )

    ordering = (
        "word",
    )


@admin.register(UserFavorite)
class UserFavoriteAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "vocabulary",
    )

    search_fields = (
        "user__username",
        "vocabulary__word",
    )


@admin.register(StudyProgress)
class StudyProgressAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "vocabulary",
        "reviewed",
        "last_reviewed",
    )

    search_fields = (
        "user__username",
        "vocabulary__word",
    )

@admin.register(StudyFavorite)
class StudyFavoriteAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "study_word",
    )

    search_fields = (
        "user__username",
        "study_word__word",
    )