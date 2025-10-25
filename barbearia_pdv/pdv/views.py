from django.shortcuts import render, redirect
from django.contrib.auth import login as auth_login, authenticate, logout
from django.contrib.auth.models import User
from .models import Cliente, Servico, Agendamento
from .forms import ClienteForm, ServicoForm, AgendamentoForm, UserRegistrationForm
from django.contrib.auth.decorators import login_required

# Create your views here.

def login_view(request):
  if request.method == 'POST':
    username = request.POST.get('username')
    password = request.POST.get('password')
    user = authenticate(request, username = username, password = password)
    if user is not None:
      auth_login(request, user)
      return redirect('dashboard')
  return render (request, 'pdv/login.html')

def logout_view(request):
  logout(request)
  return redirect('login')

def register_view(request):
  if request.method == 'POST':
    form = UserRegistrationForm(request.POST)
    if form.is_valid():
      user = form.save(commit = False)
      user.set_password(form.cleaned_data['password'])
      user.save()
      return redirect('login')
  else:
    form = UserRegistrationForm()
  return render (request, 'pdv/register.html', {'form': form})

@login_required
def dashboard(request):
  return render(request, 'pdv/ dashboard.hmtl')

@login_required
def criar_cliente(request):
  if request.methed == 'POST':
    form = ClienteForm(request.POST)
    if form.is_valid():
        form.save()
        return redirect('clientes')
  else:
    form = ClienteForm()
    return render(request, 'pdv/criar_cliente.html',{'from': form})
  
@login_required
def clientes_view(request):
  cliente = Cliente.object.all()
  return render(request, 'pdv/criar_cliente.html',{'cliente': cliente})

@login_required
def criar_agendamento(request):
  if request.method == 'POST':
    form = AgendamentoForm(request.POST)
    if form.is_valid():
        form.save()
        return redirect('agendamentos')
  else:
    form = AgendamentoForm()
  return render(request, 'pdv/agendamento.html', {'form': form})

@login_required
def agendamentos_view(request):
  agendamentos = Agendamento.objects.all()
  return render(request, 'pdv/agendamento.html', {'agendamentos': agendamentos})

@login_required
def criar_servico(request):
  if request.method == 'POST':
    form = ServicoForm(request.POST)
    if form.is_valid():
        form.save()
        return redirect('servicos')
  else:
    form = ServicoForm()
  return render(request, 'pdv/criar_servico.html', {'form': form})

@login_required
def relatorios_views(request):
  agendamentos = Agendamento.objects.all()
  total_vendas = sum(agendamento.servico.preco for agendamento in agendamentos)
  return render(request, 'pdv/relatorio.html', {'agendamentos': agendamentos, 'total_vendas': total_vendas})
