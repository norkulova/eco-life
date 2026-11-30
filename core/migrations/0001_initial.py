from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone
from django.conf import settings
class Migration(migrations.Migration):
 initial = True
 dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
 operations = [
  migrations.CreateModel(name='Profile', fields=[
   ('id', models.BigAutoField(primary_key=True, serialize=False)),
   ('phone', models.CharField(max_length=15, unique=True)),
   ('chat_id', models.BigIntegerField(null=True, blank=True)),
   ('verified', models.BooleanField(default=False)),
   ('token', models.CharField(max_length=40, blank=True)),
   ('points', models.IntegerField(default=0)),
   ('user', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL))]),
  migrations.CreateModel(name='LoginCode', fields=[
   ('id', models.BigAutoField(primary_key=True, serialize=False)),
   ('code_hash', models.CharField(max_length=64)),
   ('created', models.DateTimeField(auto_now_add=True)),
   ('attempts', models.IntegerField(default=0)),
   ('profile', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.profile'))]),
  migrations.CreateModel(name='Record', fields=[
   ('id', models.BigAutoField(primary_key=True, serialize=False)),
   ('created', models.DateTimeField(default=django.utils.timezone.now)),
   ('water', models.FloatField(default=0)), ('electricity', models.FloatField(default=0)),
   ('waste', models.FloatField(default=0)), ('note', models.CharField(max_length=200, blank=True)),
   ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL))]),
  migrations.CreateModel(name='DailyChallenge', fields=[
   ('id', models.BigAutoField(primary_key=True, serialize=False)),
   ('day', models.DateField()), ('idx', models.IntegerField()), ('done', models.BooleanField(default=False)),
   ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL))],
   options={'unique_together': {('user','day')}}),
 ]
