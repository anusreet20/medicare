from django.conf.urls import url
from appointment import views
urlpatterns=[
    url('view_appointment/',views.view_appointment)

]