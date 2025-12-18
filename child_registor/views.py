from django.shortcuts import render
from child_registor.models import ChildRegister

# Create your views here.
def post_child_registor(request):
    if request.method=='POST':
        obj=ChildRegister()
        obj.child_id=1
        obj.child_name=request.POST.get('name')
        obj.dob=request.POST.get('DOB')
        obj.age=request.POST.get('Age')
        obj.gender=request.POST.get('gender')
        obj.blood_group=request.POST.get('select')
        obj.weight=request.POST.get('Weight')
        obj.address=request.POST.get('Address')
        obj.birth_certificate= request.POST.get('choosefile')
        obj.parent_details= request.POST.get('Parent_Details')
        obj.contact= request.POST.get('Contact')
        obj.save()

    return render(request,'child_registor/child_registor.html')

def view_child_registor(request):

        obj = ChildRegister.objects.all()
        context = {
            'ok': obj
     }
        return render(request, 'child_registor/view_child_details.html',context)