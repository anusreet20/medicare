from django.shortcuts import render
# Create your views here.
from blood.models import Blood
def post_blood(request):
    if request.method=='POST':
        obj=Blood()
        obj.blood_group=request.POST.get('blood_group')
        obj.name=request.POST.get('name')
        obj.age=request.POST.get('age')
        obj.address=request.POST.get('Address')
        obj.contact=request.POST.get('contact')
        obj.save()

    return render(request,'blood/post_blood.html')



def view_blood(request):
    obj = Blood.objects.all()
    context = {
        'ok': obj
    }
    return render(request,'blood/view_blood_bank.html',context)



