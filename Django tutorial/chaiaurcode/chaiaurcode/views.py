from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return render(request, "website/index.html")
    # return HttpResponse("Hello World ! You are welcome to chai and  cafe home page")
def about(request):
    return HttpResponse("Hello World ! You are welcome to chai and cafe about page")

def contact(request):
    return HttpResponse("Hello World ! You are welcome to chai and cafe contact  page")