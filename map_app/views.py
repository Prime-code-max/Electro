from django.views.generic import TemplateView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import PowerLine
from .serializers import PowerLineSerializer


class MapView(TemplateView):
    template_name = 'map_app/map.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_lines'] = PowerLine.objects.count()
        return context


class PowerLineListAPIView(APIView):
    
    def get(self, request):
        try:
            lines = PowerLine.objects.all()
            serializer = PowerLineSerializer(lines, many=True)
            return Response({
                'lines': serializer.data,
                'count': len(serializer.data)
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
