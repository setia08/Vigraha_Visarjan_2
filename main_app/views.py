from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.hashers import make_password
from django.contrib.auth.decorators import login_required
from .models import CustomUser, UserSubmission, NGOResponse
from django.http import JsonResponse
from geopy.distance import geodesic



from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import UserSubmission

@login_required
def dashboard(request):
    print(request.user.is_ngo)

    if request.user.is_ngo:
        print(request.user.is_ngo)
        received_requests = UserSubmission.objects.filter(assigned_ngo=request.user).count()
        pending_requests = UserSubmission.objects.filter(assigned_ngo=request.user, is_resolved=False).count()
        successful_visits = UserSubmission.objects.filter(assigned_ngo=request.user, is_resolved=True).count()

        context = {
            "user": request.user,
            "is_ngo": True,
            "received_requests": received_requests,
            "pending_requests": pending_requests,
            "successful_visits": successful_visits,
        }

    else:
        total_requests = UserSubmission.objects.filter(user=request.user).count()
        pending_requests = UserSubmission.objects.filter(user=request.user, is_resolved=False).count()
        resolved_requests = UserSubmission.objects.filter(user=request.user, is_resolved=True).count()

        context = {
            "user": request.user,
            "is_ngo": False,
            "total_requests": total_requests,
            "pending_requests": pending_requests,
            "resolved_requests": resolved_requests,
        }

    return render(request, "main_app/dashboard.html", context)


def register_page(request):
    return render(request, "main_app/register.html")

def login_page(request):
    return render(request, "main_app/login.html")

# Handle user registration
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import CustomUserForm
def register(request):
    if request.method == "POST":
        print("POST Data:", request.POST)
        form = CustomUserForm(request.POST, request.FILES)

        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password1"])

            if user.is_ngo and not form.cleaned_data.get("ngo_id"):
                form.add_error("ngo_id", "NGO ID is required for NGO registration.")
                return render(request, 'main_app/register.html', {'form': form})

            user.save()
            login(request, user)
            return redirect('dashboard')
        else:
            print("Form errors:", form.errors)
    else:
        form = CustomUserForm()

    return render(request, 'main_app/register.html', {'form': form})


def user_login(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect("dashboard")  
        return render(request, "main_app/login.html", {"error": "Invalid Credentials"})
    return redirect("login_page")

@login_required
def view_request(request):
    user_requests = UserSubmission.objects.filter(user=request.user)
    submission_user=UserSubmission.objects.all()
    print(submission_user)
    print(user_requests)

 
    return render(request, "main_app/view_request.html", {"user_requests": user_requests})


def user_logout(request):
    logout(request)
    return redirect("login_page")


@login_required
def user_submission(request):
    if request.method == "POST":
        image = request.FILES["image"]
        description = request.POST["description"]
        latitude = request.POST["latitude"]
        longitude = request.POST["longitude"]

        UserSubmission.objects.create(user=request.user, image=image, description=description, latitude=latitude, longitude=longitude)
        return redirect("dashboard")
    return render(request, "main_app/submit.html")

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from geopy.distance import geodesic
from .models import UserSubmission


@login_required
def resolve_request(request, request_id):
    if not request.user.is_ngo:
        return redirect("dashboard")

    submission = get_object_or_404(UserSubmission, id=request_id, assigned_ngo=request.user)
    submission_user=get_object_or_404(NGOResponse,id=request_id,submission=request.user)
    image=submission_user.confirmation_image
    print(image)
    if request.method == "POST":
        after_image = request.FILES.get("after_image")
        if after_image:
            submission.after_image = after_image
            submission.is_resolved = True
            submission.save()
            return redirect("successful_visits")

    return redirect("pending_visits")


@login_required
def nearby_submissions(request):
    if not request.user.is_ngo:
        return redirect("dashboard") 

    submissions = UserSubmission.objects.filter(assigned_ngo__isnull=True, is_resolved=False)

    nearby = [
        s for s in submissions
        if geodesic((request.user.latitude, request.user.longitude), (s.latitude, s.longitude)).km < 10
    ]

    return render(request, "main_app/nearby.html", {"submissions": nearby})

@login_required
def select_visit_date(request, submission_id):
    submission = get_object_or_404(UserSubmission, id=submission_id)
    if request.method == "POST":
        visit_date = request.POST.get("visit_date")
        submission.visit_date = visit_date
        submission.assigned_ngo = request.user 
        submission.save()
        return redirect("pending_visits")  
    return redirect("nearby_submissions")

@login_required
def pending_visits(request):
    submissions = UserSubmission.objects.filter(assigned_ngo=request.user, is_resolved=False)
    return render(request, "main_app/pending_visits.html", {"submissions": submissions})

@login_required
def resolve_submission(request, submission_id):
    submission = get_object_or_404(UserSubmission, id=submission_id, assigned_ngo=request.user)
    if request.method == "POST" and "resolved_image" in request.FILES:
        submission.resolved_image = request.FILES["resolved_image"]
        submission.is_resolved = True
        submission.save()
        return redirect("successful_visits")  
    return redirect("pending_visits")

@login_required
def successful_visits(request):
    user=request.user
    submissions = UserSubmission.objects.filter(assigned_ngo=user,is_resolved=True)
    print(user,submissions)
    return render(request, "main_app/successful_visits.html", {"submissions": submissions})