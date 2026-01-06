# views.py
from pipeline.models import APIEvent

class ExampleAPIView(APIView):

    def post(self, request):
        APIEvent.objects.create(
            event_type="USER_ACTION",
            payload={
                "user_id": request.user.id
            }
        )
        return Response({"status": "ok"})
