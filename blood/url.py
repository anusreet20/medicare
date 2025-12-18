from django.conf.urls import url
from blood import views
urlpatterns=[
    url('post_blood/', views.post_blood),
    url('view_blood/', views.view_blood),


]