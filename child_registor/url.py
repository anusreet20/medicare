from django.conf.urls import url
from child_registor import views
urlpatterns=[
    url('post_child_registor/', views.post_child_registor),
    url('view_child_registor/', views.view_child_registor),

]