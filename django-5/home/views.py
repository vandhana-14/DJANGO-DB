from django.shortcuts import render
from .models import user , products
# Create your views here.
def home (request):
    
    product= products.objects.all()
    return render(request,'index.html',{'products':products})