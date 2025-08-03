from django.shortcuts import render
from .models import ChaiVarity

# Create your views here.
def all_tea(request):
  teas = chaiVariety.objects.all()
  return render(request, 'tea/all_tea.html')