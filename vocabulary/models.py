from django.db import models
from django.contrib.auth.models import User

class Vocabulary(models.Model):

    word = models.CharField(max_length=100)

    meaning = models.TextField()

    example = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["word"]

    def __str__(self):
        return self.word

class StudyWord(models.Model):

    DISPLAY_CHOICES = [
        ("vocabulary", "Vocabulary"),
        ("study", "Study"),
    ]

    word = models.CharField(max_length=100)

    meaning = models.TextField()

    example = models.TextField(blank=True)

    show_in = models.CharField(
        max_length=20,
        choices=DISPLAY_CHOICES,
        default="study"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["word"]

    def __str__(self):
        return self.word
    
class UserFavorite(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    vocabulary = models.ForeignKey(
        Vocabulary,
        on_delete=models.CASCADE
    )

    class Meta:
        unique_together = ("user", "vocabulary")

    def __str__(self):
        return f"{self.user.username} - {self.vocabulary.word}"

class StudyFavorite(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    study_word = models.ForeignKey(
        StudyWord,
        on_delete=models.CASCADE
    )

    class Meta:
        unique_together = ("user", "study_word")

    def __str__(self):
        return f"{self.user.username} - {self.study_word.word}"
    
class StudyProgress(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    vocabulary = models.ForeignKey(
        Vocabulary,
        on_delete=models.CASCADE
    )

    reviewed = models.PositiveIntegerField(default=0)

    last_reviewed = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        unique_together = ("user", "vocabulary")

    def __str__(self):
        return f"{self.user.username} - {self.vocabulary.word}"