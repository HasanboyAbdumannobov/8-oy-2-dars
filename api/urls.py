from django.urls import path
from .views import BrandView, AutomobileView

urlpatterns = [
    path('brands/', BrandView.as_view()),
    path('brands/<int:pk>/', BrandView.as_view()),
    path('automobiles/', AutomobileView.as_view()),
    path('automobiles/<int:pk>/', AutomobileView.as_view()),
]