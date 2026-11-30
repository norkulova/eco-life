from django.contrib import admin
from .models import Profile, Record, DailyChallenge
admin.site.register([Profile, Record, DailyChallenge])
