from django.shortcuts import render, redirect
from .models import User, Role
from .forms import UserForm, RoleForm
from .decorators import login_required, is_director


def index(request):
    if request.session.get('user_id'):
        u_id = request.session.get('user_id') 
        u = User.objects.get(id=u_id) 
        return render(request, 'index.html', {'user': u})
    else:
        return redirect('/login/')


def users(request):
    u_id = request.session.get('user_id')
    if not u_id:
        return redirect('/login/')
    
    u = User.objects.get(id=u_id)
    all_users = User.objects.all()
    return render(request, 'users.html', {'users': all_users, 'user': u})


def add_role(request):
    u_id = request.session.get('user_id')
    if not u_id:
        return redirect('/login')
        
    u = User.objects.get(id=u_id)
    if request.method == "POST":
        form = RoleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/users')
    else:
        form = RoleForm()

    return render(request, 'add_role.html', {'form': form, 'user': u})


def add_user(request):
    u_id = request.session.get('user_id')
    u = User.objects.get(id=u_id) if u_id else None

    if request.method == "POST":
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/login')
    else:
        form = UserForm()

    return render(request, 'add_user.html', {'form': form, 'user': u})


def login(request):
    if request.method == "GET":
        return render(request, 'login.html')
    else:
        login_val = request.POST.get('login')
        password_val = request.POST.get('pas')
        try:
            user_obj = User.objects.get(login=login_val)
            if password_val == user_obj.password:
                request.session['user_id'] = user_obj.id
                request.session['login'] = user_obj.login
                return redirect('/')
        except User.DoesNotExist:
            pass
        return redirect('/login')


def logout_view(request):
    request.session.flush()
    return redirect('/login')


# 🔐 Только для авторизованных
@login_required
def for_autorized(request):
    return render(request, 'page_for_authorized.html')

@is_director
def _director(request):
    return render(request, 'page_for_director.html')