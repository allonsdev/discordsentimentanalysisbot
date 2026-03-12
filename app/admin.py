from django.contrib import admin
from .models import *

admin.site.register(EncryptedAnalysis)
# Register your models here.
admin.site.register(ProfanityAnalysis)

admin.site.register(FullSentenceAnalysis)
