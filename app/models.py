from django.db import models

class EncryptedAnalysis(models.Model):
    message = models.CharField(max_length=500)
    sender = models.CharField(max_length=500)
    analysis = models.FloatField()  # Change from CharField to FloatField
    sent_at = models.CharField(max_length=500)
    deleted_at = models.CharField(max_length=500)

    def __str__(self):
        return f"{self.sender} {self.message}"

    class Meta:
        verbose_name_plural = "Analysis"


class FullSentenceAnalysis(models.Model):
    message = models.CharField(max_length=500)
    sender = models.CharField(max_length=500)
    analysis = models.FloatField()  # Change from CharField to FloatField
    sent_at = models.CharField(max_length=500)
    deleted_at = models.CharField(max_length=500)

    def __str__(self):
        return f"{self.sender} {self.message}"

    class Meta:
        verbose_name_plural = "FullSentence"


class ProfanityAnalysis(models.Model):
    message = models.CharField(max_length=500)
    sender = models.CharField(max_length=500)
    analysis = models.BooleanField()  # Change from CharField to FloatField
    sent_at = models.CharField(max_length=500)
    deleted_at = models.CharField(max_length=500)

    def __str__(self):
        return f"{self.sender} {self.message}"

    class Meta:
        verbose_name_plural = "Profanity"
