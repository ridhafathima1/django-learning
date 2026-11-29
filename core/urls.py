from django.urls import path
from . import views
urlpatterns=[
    path('',views.home,name='home'),
    path('doctor/',views.doctor,name='doctor'),
    path('patient/',views.patients,name='patient')
]
