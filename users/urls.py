from django.urls import path
from .views import NewsListCreateView, NewsRetrieveView, NewsUpdateView, NewsDestroyView

urlpatterns = [
    path('', NewsListCreateView.as_view(), name='news-list-create'),
    path('<int:pk>/', NewsRetrieveView.as_view(), name='news-retrieve'),
    path('<int:pk>/update/', NewsUpdateView.as_view(), name='news-update'),
    path('<int:pk>/delete/', NewsDestroyView.as_view(), name='news-destroy'),
]
