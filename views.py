from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from .models import Employee
from django.views.decorators.csrf import csrf_exempt
from .serializers import Employeeserializer
import json

# Create your views here.

 
#To Get all_users without  using Serializer:
def get_all_users(request):
    if request.method=="GET":
        emp_data=Employee.objects.all()        #for fetching all records from the model(Table)
        # print(emp_data)                          #It will return a Queryset
        data=emp_data.values()
        print(data)                             # instead of returning full model objects, it gives you dictionaries of field names and values.If your database is empty → you’ll see <QuerySet []> in the terminal.
        return HttpResponse("uder_data")
    


# To Get all_users using Serializer:
@csrf_exempt
def all_users(request):
    users=Employee.objects.all()
    serial=Employeeserializer(users,many=True)  #Tells the serializer that we are serializing a list of objects
    return JsonResponse({"users":serial.data})  #Objects are converted into JSON / it is a python list or dictionary


#To Post User:
@csrf_exempt
def create_employee(request):
    if request.method == "POST":
        user_data = json.loads(request.body)
        serializer = Employeeserializer(data=user_data)

        # Validate and save
        if serializer.is_valid():
            serializer.save()
            return HttpResponse("created")
        
# To updare user:
@csrf_exempt
def update_user(req,id):
    try:
        single_user=Employee.objects.get(emp_id=id)
        user_data=json.loads(req.body)
        serializer=Employeeserializer(single_user,user_data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return HttpResponse("created")
        else:
            return HttpResponse("invalid")
    except:
        return HttpResponse("userr not found")
    
@csrf_exempt
def delete_user(req,id):
    single_user=Employee.objects.get(emp_id=id)
    single_user.delete()
    return HttpResponse("employee deleted")

        
