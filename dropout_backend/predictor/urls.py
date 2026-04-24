from django.urls import path
from .views import predict, get_students, upload_students

urlpatterns = [
    path('predict/', predict),
    path('students/', get_students),
    path('upload/', upload_students),   
]