from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Information


@login_required
def index(request):
    user_information = Information.objects.filter(user=request.user)
    context = {'credentials': user_information}
    return render(request, 'passwordManager/index.html', context)


@login_required
def add_information(request):
    if request.method == 'POST':
        site = request.POST.get('site_name')
        uname = request.POST.get('site_username')
        pword = request.POST.get('site_password')

        Information.objects.create(
            user=request.user,
            site_name=site,
            site_username=uname,
            site_password=pword
        )
        return redirect('index')

    return render(request, 'passwordManager/add.html')