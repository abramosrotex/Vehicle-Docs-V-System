from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from .forms import SignUpForm, DocumentUploadForm
from .models import VehicleDocument

# Create your views here.

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('upload_documents')
    
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account Created Successfully!')
            return redirect('upload_documents')
    else:
        form = SignUpForm()
    return render(request, 'verification/signup.html', {'form': form})
    
def login_view(request):
    if request.user.is_authenticated:
        return redirect('upload_documents')
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST or None)

        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back {username}!')
                return redirect('upload_documents')
        else:
            messages.error(request, 'Invalid Credentials (username or Password)')
    
    else:
        form = AuthenticationForm()
    return render(request, 'verification/login.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'Successfully Logged Out!')
    return redirect('login')

@login_required
def upload_documents(request):
    if request.method == 'POST':
        form = DocumentUploadForm(request.POST, request.FILES)
        if form.is_valid():
            document = form.save(commit=False)
            document.user = request.user
            document.save()
            messages.success(request, 'Document Uploaded Successfully')
            return redirect('upload_documents')
    
    else:
        form = DocumentUploadForm()
    
    documents = VehicleDocument.objects.filter(user=request.user)
    return render(request, 'verification/upload.html', {
        'form': form,
        'documents': documents
    })



            
