from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15, unique=True)
    chat_id = models.BigIntegerField(null=True, blank=True)
    verified = models.BooleanField(default=False)
    token = models.CharField(max_length=40, blank=True)
    points = models.IntegerField(default=0)
    def __str__(self): return f'{self.user.get_full_name()} ({self.phone})'

class LoginCode(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE)
    code_hash = models.CharField(max_length=64)
    created = models.DateTimeField(auto_now_add=True)
    attempts = models.IntegerField(default=0)

class Record(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created = models.DateTimeField(default=timezone.now)
    water = models.FloatField(default=0)
    electricity = models.FloatField(default=0)
    waste = models.FloatField(default=0)
    note = models.CharField(max_length=200, blank=True)

class DailyChallenge(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    day = models.DateField()
    idx = models.IntegerField()
    done = models.BooleanField(default=False)
    class Meta: unique_together = ('user', 'day')
