from django.shortcuts import render

from django.http import HttpResponse



def home_page_view(request):
    return HttpResponse("Homepage")
def about_page_view(request):  # new
    context = {
        "name": "raji",
        "age": 22,  # new
    }
    return render(request, "pages/about.html",context)