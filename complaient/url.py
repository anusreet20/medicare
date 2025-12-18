from django.conf.urls import url
from complaient import views
urlpatterns=[

    url('view_complient/',views.view_complaient),
    url('post_complient/',views.post_complaient),
]