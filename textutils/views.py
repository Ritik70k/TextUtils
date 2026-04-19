# this file is created by me
from django.shortcuts import redirect,render
from django.http import HttpResponse
from django.urls import *

def index(request):
    return render (request, 'index.html')

def about(request):
    return render(render,'about.html')
def contact(request):
    return render(render,'contact.html')

def analyze(request):
    djtext = request.POST.get('text', 'default')
    removepunc = request.POST.get('removepunc', 'off')
    fullcaps = request.POST.get('fullcaps', 'off')
    removenewline = request.POST.get('removenewline', 'off')
    extraspaceremover = request.POST.get('extraspaceremover', 'off')
    charcounter = request.POST.get('charcounter', 'off')
    punctuation = '''!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~'''
    if removepunc == 'on':
        analyzed=""
        for char in djtext:
            if char not in punctuation:
                analyzed += char
        params = {'purpose':'Remove punctuations', 'analyzed':analyzed}
        return render(request, 'analyze.html', params)
    elif(fullcaps == "on"):
        analyzed = ""
        for char in djtext:
            analyzed = analyzed + char.upper()
        params = {'purpose':'Converted to upper case', 'analyzed':analyzed}
        return render(request, 'analyze.html', params)
    elif(removenewline == "on"):
        analyzed = ""
        for char in djtext:
            if char != "\n" and char != "\r":
                analyzed += char
        params = {'purpose':'Removed New Lines', 'analyzed':analyzed}
        return render(request, 'analyze.html', params)
    elif(extraspaceremover == "on"):
        analyzed = ""
        for index, char in enumerate(djtext):
            if not (djtext[index] == " " and djtext[index+1] == " "):
                analyzed += char
        params = {'purpose':'Removed Extra Spaces', 'analyzed':analyzed}
        return render(request, 'analyze.html', params)
    elif(charcounter == "on"):
        count = 0
        for index, char in enumerate(djtext):
            if not (djtext[index] == " "):
                count += 1
        params = {'purpose':'Character Counter(except spacecs)', 'analyzed':count}
        return render(request, 'analyze.html', params)

    else:
        return HttpResponse("Error, Pls check the checkbox")