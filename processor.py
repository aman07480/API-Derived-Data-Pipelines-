# pipeline/processor.py
from pipeline.models import APIEvent, UserStats
from django.utils.timezone import now

def process_user_activity(event):
    stats, _ = UserStats.objects.get_or_create(
        user_id=event.payload["user_id"]
    )

    stats.total_requests += 1
    stats.last_seen = now()
    stats.save()
