from django.contrib import admin
from credin.models import contact
from credin.models import indexmess
from credin.models import userregister
from credin.models import expert
from credin.models import wallet
from credin.models import advicedata

# Register your models here.


class contactadmin(admin.ModelAdmin):
    list_display=['name','email']

admin.site.register(contact,contactadmin)



class mesadmin(admin.ModelAdmin):
    list_display=['mname','memail','mmessage']

admin.site.register(indexmess,mesadmin)



class regadmin(admin.ModelAdmin):
    list_display=['country','name','gender','username','password']

admin.site.register(userregister,regadmin)




class expertadmin(admin.ModelAdmin):
    list_display=['expid','exppass']

admin.site.register(expert,expertadmin)



class walletadmin(admin.ModelAdmin):
    list_display=['servicepro','cardname','cardnum','expdate']

admin.site.register(wallet,walletadmin)




class advicedataadmin(admin.ModelAdmin):
    list_display=['advtype','question','answer']

admin.site.register(advicedata,advicedataadmin)
