from django.shortcuts import render,redirect
from .models import Doctor
from .forms import AppointmentForm
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required


def home(req):
    doctors=Doctor.objects.all()
    return render(req,'home.html',{'doctors':doctors})

@login_required
def book_appointment(req):
    form = AppointmentForm()

    if req.method == 'POST':
        form = AppointmentForm(req.POST)

        if form.is_valid():
            form.save()
            
            messages.success(req,"Appointment Booked Successfully!")

    return render(req, 'book.html', {'form': form})

def signup(request):

    form = UserCreationForm()

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('login')

    return render(request, 'signup.html', {'form': form})

