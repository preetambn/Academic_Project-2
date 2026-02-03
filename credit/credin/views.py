from django.shortcuts import render, HttpResponse ,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib.auth import login as auth_login
from .models import contact
from .models import indexmess
from .models import expert
from .models import wallet
from .models import advicedata
from .models import userregister
from django.shortcuts import render
from detector.forms import UploadFileForm
from detector.ml_model import detect_fraud
import tempfile
import os
# Create your views here.

def index(request):
	return render(request,'index.html')
def register(request):
	if request.method == 'POST':
		uname=request.POST.get('username')
		email=request.POST.get('email')
		password=request.POST.get('password')
		my_user=User.objects.create_user(uname,email,password)
		my_user.save() 
		return HttpResponse("user has been registred")
	return render(request, 'register.html')
def login(request):
	if request.method=='POST':
		username=request.POST.get('username')
		password=request.POST.get('password')
		users=authenticate(request,username=username,password=password)
		if users is not None:
			auth_login(request,users)
			return redirect('userenv')
		else:
			return redirect('loginagain')
		
	return render(request, 'login.html')  	
def loginexp(request):
	if request.method=='POST':
		username=request.POST.get('expusername')
		password=request.POST.get('exppassword')
		users=authenticate(request,username=username,password=password)
		if users is not None:
			auth_login(request,users)
			return redirect('expenv')
		else:
			return redirect('loginagainexp')
	return render(request, 'loginexp.html') 

def contactus(request):
  	return render(request, 'contactus.html')
def aboutus(request):
  	return render(request, 'aboutus.html') 
def adminlogin(request):
  	return render(request, 'adminlogin.html')  
def adminlogininput(request):
  	return render(request, 'adminlogininput.html')  
def adminenv(request):
  	return render(request, 'adminenv.html')    		
def userenv(request):
	if request.method == 'POST':
		form = UploadFileForm(request.POST, request.FILES)
		if form.is_valid():
			file = request.FILES['file']
			with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as tmp:
				for chunk in file.chunks():
					tmp.write(chunk)
				tmp_path = tmp.name

			result_df = detect_fraud(tmp_path)
			os.remove(tmp_path)
			
			fraud_df = result_df[result_df["Prediction"] == "Fraud"]
			fraud_data = fraud_df.to_dict(orient="records")

			return render(request, 'result.html', {
                'fraud_data': fraud_data
            })

	else:
		form = UploadFileForm()
	return render(request, 'userenv.html', {'form': form})

def emicalc(request):
  	return render(request, 'emicalc.html')
def taxcalc(request):
  	return render(request, 'taxcalc.html')
def debtcalc(request):
  	return render(request, 'debtcalc.html')
def adminexpert(request):
  	return render(request, 'adminexpert.html')  
def addexp(request):
  	return render(request, 'addexp.html')  
def eadvice(request):
  	return render(request, 'eadvice.html')
def cibilmet(request):
  	return render(request, 'cibilmet.html')  
def cibil(request):
  	return render(request, 'cibil.html')  		    		
def charger(request):
  	return render(request, 'charger.html')
def construct(request):
  	return render(request, 'construct.html')
def loginagain(request):
  	return render(request, 'loginagain.html')
def loginagainexp(request):
  	return render(request, 'loginagainexp.html')
def forgotpass(request):
  	return render(request, 'forgotpass.html')
def forgotpassexp(request):
  	return render(request, 'forgotpassexp.html')
# new Implemettaion
def chatmodel(request):
  	return render(request, 'chatmodel.html') 




def useradv(request):
	advdata=advicedata.objects.all()
	showadvdata={
	'expdata':advdata
	}
	return render(request, 'useradv.html',showadvdata)


def expenv(request):
	advdata=advicedata.objects.all()
	showadvdata={
	'expdata':advdata
	}
	return render(request, 'expenv.html',showadvdata)  	

def savecc(request):
	carddata=wallet.objects.all()
	showcard={
	'cards':carddata
	}
	
	return render(request, 'savecc.html',showcard)

def adminmessage(request):
	messagedata=indexmess.objects.all()
	showmessage={
	'messages':messagedata
	}
	
	return render(request, 'adminmessage.html',showmessage)




def contactusrequest(request):
	contactdata=contact.objects.all()
	showcontact={
	'contact':contactdata
	}
	
	return render(request, 'contactusrequest.html',showcontact)



def expertadmin(request):
	expertdata = expert.objects.all()
	showexpert={
	'experts':expertdata
	}
	
	return render(request, 'expertadmin.html',showexpert)


def usersadmin(request):
	usersdata = userregister.objects.all()
	showusers={
		'data':usersdata
	}

	return render(request, 'usersadmin.html',showusers)   	    		




#DATABASE SAVING
def savecontact(request):
	
	if request.method =='POST':
		name=request.POST['name']
		email=request.POST['email']
		my_modelcontact=contact(name=name,email=email)
		my_modelcontact.save()
	
	return redirect ('/contactus')



def saveindexmess(request):

	if request.method =='POST':
		mname=request.POST['mname']
		memail=request.POST['memail']
		mmessage=request.POST['mmessage']
		my_modelindexmess=indexmess(mname=mname,memail=memail,mmessage=mmessage)
		my_modelindexmess.save()

	return redirect ('/')


def saveexpert(request):
	if request.method == 'POST':
		expid=request.POST['expid']
		expemail=''
		exppass=request.POST['exppass']
		my_modelexpert=expert(expid=expid,exppass=exppass)
		my_modelexpert.save()
		my_exp=User.objects.create_user(expid,expemail,exppass)
		my_exp.save()

	return redirect ('/addexp')


def savesavecc(request):
	if request.method == 'POST':
		servicepro=request.POST['servicepro']
		cardname=request.POST['cardname']
		cardnum=request.POST['cardnum']
		expdate=request.POST['expdate']
		cvvcode=request.POST['cvvcode']
		my_modelsavecc=wallet(servicepro=servicepro,cardname=cardname,cardnum=cardnum,expdate=expdate,cvvcode=cvvcode)
		my_modelsavecc.save()


	return redirect ('/savecc')


def saveadvicedata(request):
	if request.method == 'POST':
		advtype=request.POST['advtype']
		question=request.POST['question']
		my_modeladvicedata=advicedata(advtype=advtype,question=question)
		my_modeladvicedata.save()
	return redirect ('/eadvice')

def saveuserregister(request):
	if request.method == 'POST':
		country=request.POST['country']
		name=request.POST['name']
		dob=request.POST['dob']
		gender=request.POST['gender']
		mob=request.POST['mob']
		email=request.POST['email']
		username=request.POST['username']
		password=request.POST['password']
		my_modelregister=userregister(country=country,name=name,dob=dob,gender=gender,mob=mob,email=email,username=username,password=password)
		my_modelregister.save()
		my_user=User.objects.create_user(username,email,password)
		my_user.save()
	return redirect ('/login')




#DLETING THE DATA

def deluser(request,id):
	a=userregister.objects.get(pk=id)
	a.delete()
	return redirect ('/usersadmin')


def delexp(request,id):
	b=expert.objects.get(pk=id)
	b.delete()
	return redirect ('/expertadmin')

def delmess(request,id):
	c=indexmess.objects.get(pk=id)
	c.delete()
	return redirect ('/adminmessage')

def delreq(request,id):
	d=contact.objects.get(pk=id)
	d.delete()
	return redirect ('/contactusrequest')

def delcard(request,id):
	e=wallet.objects.get(pk=id)
	e.delete()
	return redirect ('/savecc')

def delque(request,id):
	f=advicedata.objects.get(pk=id)
	f.delete()
	return redirect ('/useradv')


# Update View
def updateque(request,id):
	data=advicedata.objects.get(pk=id)
	return render(request,'updateque.html',{'data':data})

def doupdateque(request,id):
	advtype=request.POST['advtype']
	question=request.POST['question']
	answer=request.POST['answer']

	my_modelupdateadvicedata=advicedata.objects.get(pk=id)
	my_modelupdateadvicedata.delete()
	my_modelupdateadvicedata=advicedata(advtype=advtype,question=question,answer=answer)
	my_modelupdateadvicedata.save()
	return redirect('/expenv')
	
