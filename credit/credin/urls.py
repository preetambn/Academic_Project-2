"""
URL configuration for cred project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views
from detector.forms import UploadFileForm

urlpatterns = [

    path('',views.index,name='home'),

    path('register', views.register, name='register'),

    path('index', views.index, name='index'),

    path('login', views.login, name='login'),

    path('loginexp', views.loginexp, name='loginexp'), 

    path('contactus', views.contactus, name='contactus'),

    path('aboutus', views.aboutus, name='aboutus'),  

    path('adminlogin', views.adminlogin, name='adminlogin'),  

    path('adminlogininput', views.adminlogininput, name='adminlogininput'),

    path('adminenv', views.adminenv, name='adminenv'), 

    path('userenv', views.userenv, name='userenv'), 

    path('emicalc', views.emicalc, name='emicalc'), 

    path('taxcalc', views.taxcalc, name='taxcalc'), 

    path('debtcalc', views.debtcalc, name='debtcalc'),

    path('adminexpert', views.adminexpert, name='adminexpert'),

    path('addexp', views.addexp, name='addexp'),

    path('eadvice', views.eadvice, name='eadvice'),

    path('savecc', views.savecc, name='savecc'),

    path('cibilmet', views.cibilmet, name='cibilmet'),

    path('cibil', views.cibil, name='cibil'),

    path('charger', views.charger, name='charger'),

    path('construct', views.construct, name='construct'),

    path('usersadmin', views.usersadmin, name='usersadmin'),

    path('expertadmin', views.expertadmin, name='expertadmin'),

    path('contactusrequest', views.contactusrequest, name='contactusrequest'),

    path('adminmessage', views.adminmessage, name='adminmessage'),

    path('expenv', views.expenv, name='expenv'),

    path('loginagain', views.loginagain, name='loginagain'),

    path('loginagainexp', views.loginagainexp, name='loginagainexp'),

    path('forgotpass', views.forgotpass, name='forgotpass'),  

    path('forgotpassexp', views.forgotpassexp, name='forgotpassexp'),  


    # New Implementation
     path('chatmodel', views.chatmodel, name='chatmodel'),     
    

    path('savecontact/',views.savecontact,name='savecontact'),

    path('saveindexmess/',views.saveindexmess,name='saveindexmess'),

    path('saveexpert/',views.saveexpert,name='saveexpert'),

    path('savesavecc/',views.savesavecc,name='savesavecc'),

    path('saveadvicedata/',views.saveadvicedata,name='saveadvicedata'),

    path('saveuserregister/',views.saveuserregister,name='saveuserregister'),

    path('useradv/',views.useradv,name='useradv'),



    # DELETETING RECORDS

    path('deluser/<int:id>', views.deluser, name='deluser'),

    path('delexp/<int:id>', views.delexp, name='delexp'),

    path('delmess/<int:id>', views.delmess, name='delmess'),

    path('delreq/<int:id>', views.delreq, name='delreq'),

    path('delcard/<int:id>', views.delcard, name='delcard'),

    path('delque/<int:id>', views.delque, name='delque'),


    # Updating Record

    path('updateque/<int:id>', views.updateque, name='updateque'),

    path('doupdateque/<int:id>', views.doupdateque, name='doupdateque'),
    
    # path('userenv', upload_file, name='upload_file'),
]
