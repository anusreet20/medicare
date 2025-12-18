from django.shortcuts import render
from complaient.models import Complient
import datetime
# Create your views here.
def post_complaient(request):
    if request.method=='POST':
        obj=Complient()
        obj.complient_id=1
        obj.user_id=1
        obj.complient=request.POST.get('Complient')
        obj.replay="pending"
        obj.date = datetime.datetime.today()
        obj.time = datetime.datetime.now()
        obj.save()

    return render(request,'complaient/add_complient.html')

def view_complaient(request):

    return render(request,'complaient/view_complient.html')
