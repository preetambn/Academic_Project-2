from django.db import models

# Create your models here.

# ____________________________________CONTACTUS__________________________________

class contact(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)

    def __str__(self):
        return self.name
  
# ____________________________________INDEX_MESSAGE__________________________________

class indexmess(models.Model):
    mname=models.CharField(max_length=100)
    memail=models.CharField(max_length=100)
    mmessage=models.CharField(max_length=100)
    
    def __str__(self):
        return self.mname 

# ____________________________________REGISTER_USER__________________________________

class userregister(models.Model):
    country=models.CharField(max_length=100)
    name=models.CharField(max_length=100)
    dob=models.CharField(max_length=25,null=True,blank=True)
    gender=models.CharField(max_length=100)
    mob=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)

    def __str__(self):
        return self.name

# ____________________________________ADDING_EXPERT__________________________________

class expert(models.Model):
    expid=models.CharField(max_length=25)
    exppass=models.CharField(max_length=25)

    def __str__(self):
        return self.expid

# ____________________________________SAVING_CARD_DETAILS_WALLET__________________________________

class wallet(models.Model):
    servicepro=models.CharField(max_length=25)
    cardname=models.CharField(max_length=25)
    cardnum=models.CharField(max_length=25)
    expdate=models.CharField(max_length=25)
    cvvcode=models.CharField(max_length=25)

    def __str__(self):
        return self.cardname


# ____________________________________advicedata__________________________________        

class advicedata(models.Model):
    advtype=models.CharField(max_length=25)
    question=models.CharField(max_length=200)
    answer=models.CharField(max_length=200,null=True,blank=True)