from django.urls import path
from .views import (
    pending_visits, register_page, resolve_request,view_request, login_page, register, resolve_submission, successful_visits, user_login, user_logout, dashboard,
    user_submission, nearby_submissions, select_visit_date,
)
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from main_app.views import register  # Import your register view


urlpatterns = [
    path("", dashboard, name="dashboard"),  # Set the homepage to dashboard
    path("register/", register, name="register"),
    path("view-request/", view_request, name="view_request"),
    path("login/", login_page, name="login_page"),
    path("do-login/", user_login, name="user_login"),
    path("logout/", user_logout, name="user_logout"),
    path("dashboard/", dashboard, name="dashboard"),
    path("submit/", user_submission, name="user_submission"),
    path("nearby/", nearby_submissions, name="nearby_submissions"),
    path("select-visit/<int:submission_id>/", select_visit_date, name="select_visit"),
    path("pending-visits/", pending_visits, name="pending_visits"),
    path("resolve/<int:submission_id>/", resolve_submission, name="resolve_submission"),
    path("successful-visits/", successful_visits, name="successful_visits"),
    path("successful-resloved/", resolve_request, name="successful_resloved"),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


