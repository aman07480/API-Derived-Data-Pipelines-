# pipeline/runner.py

def run_pipeline():
    events = APIEvent.objects.filter(processed=False)

    for event in events:
        process_user_activity(event)
        event.processed = True
        event.save()
