from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView, PasswordResetView, PasswordChangeView
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.views import View
from django.contrib.auth.decorators import login_required 
from django.contrib.auth import logout as auth_logout
import numpy as np
import joblib
from .forms import RegisterForm, LoginForm, UpdateUserForm, UpdateProfileForm




def home(request):
    return render(request, 'users/home.html')

@login_required(login_url='users-register')


def index(request):
    return render(request, 'app/index.html')

class RegisterView(View):
    form_class = RegisterForm
    initial = {'key': 'value'}
    template_name = 'users/register.html'

    def dispatch(self, request, *args, **kwargs):
        # will redirect to the home page if a user tries to access the register page while logged in
        if request.user.is_authenticated:
            return redirect(to='/')

        # else process dispatch as it otherwise normally would
        return super(RegisterView, self).dispatch(request, *args, **kwargs)

    def get(self, request, *args, **kwargs):
        form = self.form_class(initial=self.initial)
        return render(request, self.template_name, {'form': form})

    def post(self, request, *args, **kwargs):
        form = self.form_class(request.POST)

        if form.is_valid():
            form.save()

            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}')

            return redirect(to='login')

        return render(request, self.template_name, {'form': form})


# Class based view that extends from the built in login view to add a remember me functionality

class CustomLoginView(LoginView):
    form_class = LoginForm

    def form_valid(self, form):
        remember_me = form.cleaned_data.get('remember_me')

        if not remember_me:
            # set session expiry to 0 seconds. So it will automatically close the session after the browser is closed.
            self.request.session.set_expiry(0)

            # Set session as modified to force data updates/cookie to be saved.
            self.request.session.modified = True

        # else browser session will be as long as the session cookie time "SESSION_COOKIE_AGE" defined in settings.py
        return super(CustomLoginView, self).form_valid(form)


class ResetPasswordView(SuccessMessageMixin, PasswordResetView):
    template_name = 'users/password_reset.html'
    email_template_name = 'users/password_reset_email.html'
    subject_template_name = 'users/password_reset_subject'
    success_message = "We've emailed you instructions for setting your password, " \
                      "if an account exists with the email you entered. You should receive them shortly." \
                      " If you don't receive an email, " \
                      "please make sure you've entered the address you registered with, and check your spam folder."
    success_url = reverse_lazy('users-home')


class ChangePasswordView(SuccessMessageMixin, PasswordChangeView):
    template_name = 'users/change_password.html'
    success_message = "Successfully Changed Your Password"
    success_url = reverse_lazy('users-home')


@login_required
def profile(request):
    if request.method == 'POST':
        user_form = UpdateUserForm(request.POST, instance=request.user)
        profile_form = UpdateProfileForm(request.POST, request.FILES, instance=request.user.profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Your profile is updated successfully')
            return redirect(to='users-profile')
    else:
        user_form = UpdateUserForm(instance=request.user)
        profile_form = UpdateProfileForm(instance=request.user.profile)

    return render(request, 'users/profile.html', {'user_form': user_form, 'profile_form': profile_form})
import numpy as np
import joblib
from django.shortcuts import render
from .forms import AndroidRansomwareForm

# views.py









def Basic_report(request):
    return render(request,'app/Basic_report.html')

def Metrics_report(request):
    return render(request,'app/Metrics_report.html')


def Air_db(request):
    data = AndroidRansomwareForm.objects.all()
    return render(request, 'app/Air_db.html', {'data': data})



def logout_view(request):  
    auth_logout(request)
    return redirect('/')






















































# from django.shortcuts import render, redirect
# from django.core.files.storage import FileSystemStorage
# from django.conf import settings
# import pandas as pd
# import joblib
# import os
# import logging

# from .utils import extract_features, gemini_analysis

# # ---------------- STOP ANDROGUARD DEBUG LOGS ----------------
# logging.getLogger("androguard").setLevel(logging.ERROR)

# # ---------------- LOAD MODEL ONCE ----------------
# MODEL_PATH = os.path.join(settings.BASE_DIR, 'users', 'adds.pkl')
# model = joblib.load(MODEL_PATH)

# FEATURE_ORDER = [
#     "internet_permission",
#     "overlay_permission",
#     "boot_permission",
#     "ad_sdk_present",
#     "suspicious_receiver"
# ]

# # ---------------- PAGE 1 ----------------
# def upload_page(request):
#     return render(request, "app/upload.html")

# # ---------------- PAGE 2 ----------------
# def result_page(request):

#     if request.method != "POST":
#         return redirect("upload")

#     apk_file = request.FILES.get("apk")

#     if not apk_file:
#         return redirect("upload")

#     fs = FileSystemStorage()
#     file_path = fs.save(apk_file.name, apk_file)
#     full_path = fs.path(file_path)

#     try:
#         # ---------------- FEATURE EXTRACTION ----------------
#         features = extract_features(full_path)

#         for f in FEATURE_ORDER:
#             features.setdefault(f, 0)

#         df = pd.DataFrame([features])[FEATURE_ORDER]

#         # ---------------- MODEL PREDICTION ----------------
#         pred = model.predict(df)
#         proba = model.predict_proba(df)

#         prediction = int(pred[0])
#         confidence = float(proba[0][prediction]) * 100

#         if prediction == 1:
#             result = "❌ Manipulative Advertisement Detected"
#         else:
#             result = "✅ Legitimate Advertisement"

#         # ---------------- GEMINI ANALYSIS ----------------
#         explanation = gemini_analysis(features)

#     except Exception as e:
#         result = "Error Occurred"
#         confidence = 0
#         explanation = str(e)
#         features = {}

#     finally:
#         if os.path.exists(full_path):
#             os.remove(full_path)

#     return render(request, "app/result.html", {
#         "result": result,
#         "confidence": round(confidence, 2),
#         "explanation": explanation,
#         "features": features
#     })










from django.shortcuts import render, redirect
from django.core.files.storage import FileSystemStorage
from django.conf import settings
import pandas as pd
import joblib
import os
import logging
import json

from .utils import extract_features, gemini_analysis

# ---------------- STOP ANDROGUARD DEBUG LOGS ----------------
logging.getLogger("androguard").setLevel(logging.ERROR)

# ---------------- LOAD MODEL ONCE ----------------
MODEL_PATH = os.path.join(settings.BASE_DIR, 'users', 'adds.pkl')
model = joblib.load(MODEL_PATH)

# ---------------- FEATURE ORDER ----------------
FEATURE_ORDER = [
    "internet_permission",
    "overlay_permission",
    "boot_permission",
    "ad_sdk_present",
    "suspicious_receiver"
]

# ---------------- PAGE 1 (Upload Page) ----------------
def upload_page(request):
    return render(request, "app/upload.html")


# ---------------- PAGE 2 (Result Page) ----------------
def result_page(request):

    if request.method != "POST":
        return redirect("upload")

    apk_file = request.FILES.get("apk")

    if not apk_file:
        return redirect("upload")

    fs = FileSystemStorage()
    file_path = fs.save(apk_file.name, apk_file)
    full_path = fs.path(file_path)

    try:
        # ---------------- FEATURE EXTRACTION ----------------
        features = extract_features(full_path)

        # Ensure all features exist
        for f in FEATURE_ORDER:
            features.setdefault(f, 0)

        df = pd.DataFrame([features])[FEATURE_ORDER]

        # ---------------- MODEL PREDICTION ----------------
        pred = model.predict(df)
        proba = model.predict_proba(df)

        prediction = int(pred[0])
        confidence = float(proba[0][prediction]) * 100

        # Probability split for graphs
        prob_legit = float(proba[0][0]) * 100
        prob_malicious = float(proba[0][1]) * 100

        if prediction == 1:
            result = "❌ Manipulative Advertisement Detected"
        else:
            result = "✅ Legitimate Advertisement"

        # ---------------- GEMINI ANALYSIS ----------------
        explanation = gemini_analysis(features)

        # ---------------- GRAPH DATA PREPARATION ----------------
        suspicious_count = sum(features.values())
        safe_count = len(FEATURE_ORDER) - suspicious_count

        graph_data = {
            "labels": FEATURE_ORDER,
            "values": [features[f] for f in FEATURE_ORDER],
            "suspicious_count": suspicious_count,
            "safe_count": safe_count,
            "prob_legit": round(prob_legit, 2),
            "prob_malicious": round(prob_malicious, 2)
        }

    except Exception as e:
        result = "Error Occurred"
        confidence = 0
        explanation = str(e)
        features = {}
        graph_data = {}

    finally:
        # Delete uploaded file after processing
        if os.path.exists(full_path):
            os.remove(full_path)

    return render(request, "app/result.html", {
        "result": result,
        "confidence": round(confidence, 2),
        "explanation": explanation,
        "features": features,
        "features_json": json.dumps(features),
        "graph_data": json.dumps(graph_data)
    })