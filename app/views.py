from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import BloodAvailability, Campaign, BloodRequest, Donor
from .forms import UserRegisterForm, BloodRequestForm, DonorForm, LoginForm


def home(request):
    """Home page with hero section"""
    campaigns = Campaign.objects.all()[:3]
    blood_data = BloodAvailability.objects.all()
    
    # Calculate stats
    total_requests = BloodRequest.objects.count()
    active_donors = Donor.objects.count()
    
    context = {
        'campaigns': campaigns,
        'blood_data': blood_data,
        'total_requests': total_requests,
        'active_donors': active_donors,
    }
    return render(request, 'app/home.html', context)


def availability(request):
    """Blood availability page with filters"""
    blood_data = BloodAvailability.objects.all()
    
    # Filter by city
    city = request.GET.get('city', 'all')
    if city != 'all':
        blood_data = blood_data.filter(city=city)
    
    # Filter by blood group
    group = request.GET.get('group', '').upper()
    if group:
        blood_data = blood_data.filter(blood_group=group)
    
    context = {
        'blood_data': blood_data,
        'selected_city': city,
        'selected_group': group,
    }
    return render(request, 'app/availability.html', context)


def campaigns(request):
    """Campaigns listing page"""
    campaigns_list = Campaign.objects.all()
    context = {'campaigns': campaigns_list}
    return render(request, 'app/campaigns.html', context)


def campaign_detail(request, pk):
    """Campaign detail page"""
    campaign = get_object_or_404(Campaign, pk=pk)
    context = {'campaign': campaign}
    return render(request, 'app/campaign_detail.html', context)


@login_required
def request_blood(request):
    """Request blood page"""
    if request.method == 'POST':
        form = BloodRequestForm(request.POST)
        if form.is_valid():
            blood_req = form.save(commit=False)
            blood_req.user = request.user
            blood_req.save()
            messages.success(request, 'Blood request submitted successfully!')
            return redirect('home')
    else:
        form = BloodRequestForm()
    
    context = {'form': form}
    return render(request, 'app/request_blood.html', context)


@login_required
def my_requests(request):
    """User's blood requests"""
    requests = BloodRequest.objects.filter(user=request.user)
    context = {'requests': requests}
    return render(request, 'app/my_requests.html', context)


@login_required
def become_donor(request):
    """Register as donor"""
    if Donor.objects.filter(user=request.user).exists():
        messages.info(request, 'You are already registered as a donor!')
        return redirect('home')
    
    if request.method == 'POST':
        form = DonorForm(request.POST)
        if form.is_valid():
            donor = form.save(commit=False)
            donor.user = request.user
            donor.save()
            messages.success(request, 'Successfully registered as a donor!')
            return redirect('home')
    else:
        form = DonorForm()
    
    context = {'form': form}
    return render(request, 'app/become_donor.html', context)


def register(request):
    """User registration page"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('home')
    else:
        form = UserRegisterForm()
    
    context = {'form': form}
    return render(request, 'app/register.html', context)


def user_login(request):
    """User login page"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            try:
                user = authenticate(request, username=email, password=password)
                if user is not None:
                    login(request, user)
                    messages.success(request, f'Welcome {user.first_name}!')
                    return redirect('home')
                else:
                    messages.error(request, 'Invalid credentials!')
            except Exception as e:
                messages.error(request, f'Login failed: {str(e)}')
    else:
        form = LoginForm()
    
    context = {'form': form}
    return render(request, 'app/login.html', context)


def user_logout(request):
    """User logout"""
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('home')


@login_required
def profile(request):
    """User profile page"""
    try:
        donor = Donor.objects.get(user=request.user)
    except Donor.DoesNotExist:
        donor = None
    
    requests = BloodRequest.objects.filter(user=request.user)
    
    context = {
        'donor': donor,
        'requests': requests,
    }
    return render(request, 'app/profile.html', context)
