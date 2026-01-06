# pipeline/models.py
from django.db import models

class APIEvent(models.Model):
    event_type = models.CharField(max_length=100)
    payload = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)


# pipeline/models.py
class UserStats(models.Model):
    user_id = models.IntegerField(unique=True)
    total_requests = models.IntegerField(default=0)
    last_seen = models.DateTimeField()
