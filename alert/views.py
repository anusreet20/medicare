from django.shortcuts import render
from alert.models import Alert
import datetime
# Create your views here.
def post_alert(request):
    if request.method=='POST':
        obj=Alert()
        obj.user_id=1
        obj.alert=request.POST.get('ALERT')
        obj.date=datetime.datetime.today()
        obj.time=datetime.datetime.now()
        obj.save()

    return render(request,'alert/post_alert.html')

def view_alert(request):
    obj=Alert.objects.all()
    context={
        'ok': obj
    }

    return render(request,'alert/view_alert.html',context)