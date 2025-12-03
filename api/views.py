from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView


from rest_framework.viewsets import ModelViewSet

from .models import Item
from .serializers import ItemSerializer

class ItemViewSet(ModelViewSet):
    serializer_class = ItemSerializer

    def get_queryset(self):
        queryset = Item.objects.all()

        if self.action == 'list':
            status = self.request.query_params.get('status')

            if status:
                if status.lower() == 'true':
                    queryset = queryset.filter(status=True)
                
                elif status.lower() == 'false':
                    queryset = queryset.filter(status=False)
        return queryset









