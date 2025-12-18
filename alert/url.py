from django.conf.urls import url
from alert import views
urlpatterns=[
    url('post_alert/',views.post_alert),
    url('view_alert/',views.view_alert)
]