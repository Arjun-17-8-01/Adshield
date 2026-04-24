from django.urls import path
from .views import home,index, profile, RegisterView,logout_view
from . import views

urlpatterns = [
    path('', home, name='users-home'),
    path('register/', RegisterView.as_view(), name='users-register'),
    path('profile/', profile, name='users-profile'),
    path('logout_view/',logout_view,name='logout_view'),
    path('index/', index, name='users-index'),
    path('Basic_report/',views.Basic_report,name='Basic_report'),
 
    path('Air_db',views.Air_db,name='Air_db'),
    path("upload/", views.upload_page, name="upload"),
   

    # path('apk_predict', apk_predict, name='apk_predict'),
    path("result/", views.result_page, name="result"),

   
    
   
    
    
    
    ]


 