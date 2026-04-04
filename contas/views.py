from django.shortcuts import render
from django.contrib.auth.decorators import login_required


@login_required(login_url='/admin/login/') 
def dashboard(request):
    # Mudamos aqui para renderizar a página específica
    return render(request, 'contas/dashboard.html')