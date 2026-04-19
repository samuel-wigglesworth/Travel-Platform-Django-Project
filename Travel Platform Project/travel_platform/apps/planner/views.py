from django.shortcuts import render
from .models import Trip

def trip_list(request):
    trips = Trip.objects.all()
    return render(request, 'planner/list.html', {'trips': trips})