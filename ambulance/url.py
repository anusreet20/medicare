from django.conf.urls import url
from ambulance import views
urlpatterns=[

    url('view_ambulance/',views.view_ambulance),
    url('post_ambulance/',views.post_ambulance)
    ]