from django.shortcuts import render
from ambulance.models import Ambulance
# Create your views here.

def post_ambulance(request):
        if request.method == 'POST':
            obj = Ambulance()
            obj.name= request.POST.get('user')
            obj.contact=request.POST.get('CONTACT')
            obj.save()
        return render(request,'ambulance/post_ambulance.html')


def view_ambulance(request):
    obj=Ambulance.objects.all()
    context={
        'ok': obj
    }
    return render(request,'ambulance/view_ambulance.html',context)