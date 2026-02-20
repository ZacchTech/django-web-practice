from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request,'Web_App/index.html')