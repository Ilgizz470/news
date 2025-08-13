from rest_framework import generics
from .models import News
from .serializers import NewsSerializer

class NewsListCreateView(generics.ListAPIView):
    queryset = News.objects.all()
    serializer_class = NewsSerializer

class NewsRetrieveView(generics.RetrieveAPIView):
    queryset = News.objects.all()
    serializer_class = NewsSerializer

class NewsUpdateView(generics.UpdateAPIView):
    queryset = News.objects.all()
    serializer_class = NewsSerializer

class NewsDestroyView(generics.DestroyAPIView):
    queryset = News.objects.all()
    serializer_class = NewsSerializer
