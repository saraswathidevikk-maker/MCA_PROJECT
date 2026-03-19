from django.shortcuts import render

# Create your views here.
from django.db.models import Max
from .models import user_login

def index(request):
    return render(request, './myapp/index.html')


def about(request):
    return render(request, './myapp/about.html')


def contact(request):
    return render(request, './myapp/contact.html')

########################### ADMIN ##############################
def admin_login(request):
    if request.method == 'POST':
        un = request.POST.get('un')
        pwd = request.POST.get('pwd')
        #print(un,pwd)
        #query to select a record based on a condition
        ul = user_login.objects.filter(uname=un, passwd=pwd, u_type='admin')

        if len(ul) == 1:
            request.session['user_name'] = ul[0].uname
            request.session['user_id'] = ul[0].id
            return render(request,'./myapp/admin_home.html')
        else:
            msg = '<h1> Invalid Uname or Password !!!</h1>'
            context ={ 'msg1':msg }
            return render(request, './myapp/admin_login.html',context)
    else:
        msg = ''
        context ={ 'msg1':msg }
        return render(request, './myapp/admin_login.html',context)


def admin_home(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)
    else:
        return render(request,'./myapp/admin_home.html')


def admin_logout(request):
    try:
        del request.session['user_name']
        del request.session['user_id']
    except:
        return admin_login(request)
    else:
        return admin_login(request)

def admin_changepassword(request):
    if request.method == 'POST':
        opasswd = request.POST.get('opasswd')
        npasswd = request.POST.get('npasswd')
        cpasswd = request.POST.get('cpasswd')
        uname = request.session['user_name']
        try:
            ul = user_login.objects.get(uname=uname,passwd=opasswd,u_type='admin')
            if ul is not None:
                ul.passwd=npasswd
                ul.save()
                context = {'msg': 'Password Changed'}
                return render(request, './myapp/admin_changepassword.html', context)
            else:
                context = {'msg': 'Password Not Changed'}
                return render(request, './myapp/admin_changepassword.html', context)
        except user_login.DoesNotExist:
            context = {'msg': 'Password Err Not Changed'}
            return render(request, './myapp/admin_changepassword.html', context)
    else:
        context = {'msg': ''}
        return render(request, './myapp/admin_changepassword.html', context)

from datetime import datetime
from .models import staff_details
# 6. staff_details - id, user_id, fname, lname, designation, gender, email, contact, status

def admin_staff_details_add(request):
    if request.method == 'POST':

        designation = request.POST.get('designation')
        fname = request.POST.get('fname')
        lname = request.POST.get('lname')
        gender = request.POST.get('gender')
        email = request.POST.get('email')
        contact = request.POST.get('contact')
        password = request.POST.get('pwd')
        uname=email
        status = "new"

        ul = user_login(uname=uname, passwd=password, u_type='staff')
        ul.save()
        user_id = user_login.objects.all().aggregate(Max('id'))['id__max']

        sd = staff_details(user_id=user_id, fname=fname, 
                        lname=lname, gender=gender,
                        designation=designation, 
                        contact=contact, email=email )
        sd.save()

        print(user_id)
        context = {'msg': 'Staff Registered'}
        return render(request, 'myapp/admin_staff_details_add.html',context)

    else:
        return render(request, 'myapp/admin_staff_details_add.html')

def admin_staff_details_view(request):
    ul_l = user_login.objects.filter(u_type='staff')

    tm_l = []
    for u in ul_l:
        if u.id ==1:
            continue
        sd = staff_details.objects.filter(user_id=u.id).first()
        if sd:
            tm_l.append(sd)
    context = {'staff_list':tm_l,'type':'Staff Details'}
    return render(request, './myapp/admin_staff_details_view.html',context)

# 7. feedback_ id, user_id, msg, dt, tm, status
from .models import feedback
def admin_staff_feedback_view(request):

    nm_l = feedback.objects.all()
    cmd = {}
    for nm in nm_l:
        ud = staff_details.objects.filter(user_id=nm.user_id).first()
        if ud:
            cmd[nm.user_id] = f'{ud.fname} {ud.lname}'


    context = {'message_list': nm_l, 'user_list': cmd}
    return render(request, 'myapp/admin_staff_feedback_view.html', context)

# 2. dam_master - id, dam_name, location, description, dt, status
from .models import dam_master
from datetime import datetime
def admin_dam_master_add(request):
    if request.method == 'POST':
        dam_name = request.POST.get('dam_name')
        location = request.POST.get('location')
        description = request.POST.get('description')
        dt = datetime.today().strftime('%Y-%m-%d')
        status='new'
        dm_obj = dam_master(dam_name=dam_name,
                            location=location, 
                            description=description,
                            dt=dt, status=status)
        dm_obj.save()
        context = {'msg': 'Record Added'}
        return render(request, './myapp/admin_dam_master_add.html', context)
    else:
        return render(request, './myapp/admin_dam_master_add.html')

def admin_dam_master_delete(request):
    id = request.GET.get('id')
    print('id = '+id)
    dm_obj = dam_master.objects.get(id=int(id))
    dm_obj.delete()
    msg = 'Record Deleted'
    dm_list = dam_master.objects.all()
    context = {'dam_list': dm_list, 'msg':msg}
    return render(request, './myapp/admin_dam_master_view.html',context)


def admin_dam_master_view(request):
    msg = ''
    dm_list = dam_master.objects.all()
    context = {'dam_list': dm_list, 'msg':msg}
    return render(request, './myapp/admin_dam_master_view.html',context)


# 5. dam_pic_history - id, dam_id, pic_path, dt, tm, status
from .models import dam_pic_history
from django.core.files.storage import FileSystemStorage

def admin_dam_pic_history_add(request):
    if request.method == 'POST':
        uploaded_file = request.FILES['document']
        fs = FileSystemStorage()
        pic_path = fs.save(uploaded_file.name, uploaded_file)
        dam_id = int(request.POST.get('dam_id'))
        dt = datetime.today().strftime('%Y-%m-%d')
        tm = datetime.today().strftime('%H:%M:%S')
        status='new'
        pic_obj = dam_pic_history(pic_path=pic_path,dam_id=dam_id,
                                  dt=dt, tm=tm, status=status)
        pic_obj.save()
        
        
        context = {'msg':'Uploaded','dam_id':dam_id}

        return render(request, 'myapp/admin_dam_pic_history_add.html',context)
    else:
        dam_id = int(request.GET.get('dam_id'))
       
        context = {'dam_id': dam_id}

        return render(request, 'myapp/admin_dam_pic_history_add.html',context)


def admin_dam_pic_history_delete(request):
    id = request.GET.get('id')
    print("id="+id)
    
    pl_obj = dam_pic_history.objects.get(id=int(id))
    pl_obj.delete()

    dam_id = int(request.GET.get('dam_id'))
    
    msg = 'Record Deleted'
    pp_list = dam_pic_history.objects.filter(dam_id=dam_id)
 
    context = {'pic_list':pp_list,'dam_id':dam_id, 'msg':msg}
    return render(request,'myapp/admin_dam_pic_history_view.html',context)

def admin_dam_pic_history_view(request):
    dam_id = int(request.GET.get('dam_id'))
    msg = ''
    pp_list = dam_pic_history.objects.filter(dam_id=dam_id)
 
    context = {'pic_list':pp_list,'dam_id':dam_id, 'msg':msg}
    return render(request,'myapp/admin_dam_pic_history_view.html',context)

def admin_query_history_view(request):
    dam_id = int(request.GET.get('dam_id'))
    dm_l = staff_query.objects.filter(dam_id=dam_id)
    dam_list = dam_master.objects.all()
    st_list = staff_details.objects.all()    
    context = {'dataset_list':dm_l,'dam_list':dam_list, 'staff_list':st_list}
    return render(request, './myapp/admin_query_history_view.html',context)

############################################################################
################################ STAFF ##########################################

from .models import staff_details

def staff_login_check(request):
    if request.method == 'POST':
        uname = request.POST.get('uname')
        passwd = request.POST.get('passwd')

        ul = user_login.objects.filter(uname=uname, passwd=passwd, u_type='staff')
        print(len(ul))
        if len(ul) == 1:
            request.session['user_id'] = ul[0].id
            request.session['user_name'] = ul[0].uname
            context = {'uname': request.session['user_name']}
            #send_mail('Login','welcome'+uname,uname)
            return render(request, 'myapp/staff_home.html',context)
        else:
            context = {'msg': 'Invalid Credentials'}
            return render(request, 'myapp/staff_login.html',context)
    else:
        return render(request, 'myapp/staff_login.html')

def staff_home(request):

    context = {'uname':request.session['user_name']}
    return render(request,'./myapp/staff_home.html',context)
    #send_mail("heoo", "hai", 'snehadavisk@gmail.com')

def staff_changepassword(request):
    if request.method == 'POST':
        uname = request.session['user_name']
        new_password = request.POST.get('new_password')
        current_password = request.POST.get('current_password')
        print("username:::" + uname)
        print("current_password" + str(current_password))

        try:

            ul = user_login.objects.get(uname=uname, passwd=current_password)

            if ul is not None:
                ul.passwd = new_password  # change field
                ul.save()
                context = {'msg':'Password Changed Successfully'}
                return render(request, './myapp/staff_changepassword.html',context)
            else:
                context = {'msg': 'Password Not Changed'}
                return render(request, './myapp/staff_changepassword.html', context)
        except user_login.DoesNotExist:
            context = {'msg': 'Password Not Changed'}
            return render(request, './myapp/staff_changepassword.html', context)
    else:
        return render(request, './myapp/staff_changepassword.html')



def staff_logout(request):
    try:
        del request.session['user_name']
        del request.session['user_id']
    except:
        return staff_login_check(request)
    else:
        return staff_login_check(request)

def staff_staff_details_view(request):
    ul_l = user_login.objects.filter(u_type='staff')

    tm_l = []
    for u in ul_l:
        if u.id ==1:
            continue
        sd = staff_details.objects.filter(user_id=u.id).first()
        if sd:
            tm_l.append(sd)
    context = {'staff_list':tm_l,'type':'Staff Details'}
    return render(request, './myapp/staff_staff_details_view.html',context)

from .models import feedback
def staff_feedback_add(request):
    if request.method == 'POST':

        dt = datetime.today().strftime('%Y-%m-%d')
        tm = datetime.today().strftime('%H:%M:%S')

        msg = request.POST.get('msg')

        user_id=int(request.session['user_id'])
        ####################
        km = feedback(user_id=user_id, msg=msg, dt=dt, tm=tm,status='ok')
        km.save()
        context = {'msg': 'feedback posted'}
        return render(request, 'myapp/staff_feedback_add.html', context)
    else:

        context = {}

        return render(request, 'myapp/staff_feedback_add.html',context)

def staff_feedback_delete(request):
    id = request.GET.get('id')
    print("id=" + id)

    nm = feedback.objects.get(id=int(id))
    nm.delete()
    user_id = int(request.session['user_id'])
    nm_l = feedback.objects.filter(user_id=user_id)
    cmd = {}
    for nm in nm_l:
        ud = staff_details.objects.get(user_id=nm.user_id)
        cmd[nm.user_id] = f'{ud.fname} {ud.lname}'

    context = {'message_list': nm_l, 'user_list': cmd,'msg':'Deleted'}
    return render(request, 'myapp/staff_feedback_view.html', context)

def staff_feedback_view(request):
    user_id = int(request.session['user_id'])
    nm_l = feedback.objects.filter(user_id=user_id)
    cmd = {}
    for nm in nm_l:
        ud = staff_details.objects.get(user_id=nm.user_id)
        cmd[nm.user_id] = f'{ud.fname} {ud.lname}'


    context = {'message_list': nm_l, 'user_list': cmd}
    return render(request, 'myapp/staff_feedback_view.html', context)

def staff_dam_master_view(request):
    msg = ''
    dm_list = dam_master.objects.all()
    context = {'dam_list': dm_list, 'msg':msg}
    return render(request, './myapp/staff_dam_master_view.html',context)

def staff_dam_pic_history_view(request):
    dam_id = int(request.GET.get('dam_id'))
    msg = ''
    pp_list = dam_pic_history.objects.filter(dam_id=dam_id)
 
    context = {'pic_list':pp_list,'dam_id':dam_id, 'msg':msg}
    return render(request,'myapp/staff_dam_pic_history_view.html',context)


# 8. staff_query - id, user_id, dam_id, Unit_Weight,Cohesion,Internal_Friction_Angle ,Slope_Angle,Slope_Height ,Pore_Water_Pressure_Ratio,Reinforcement_Numeric,Factor_of_Safety, dt, tm
from .models import staff_query
import os
from project.settings import BASE_DIR
from .dam_ml_algo_handler import get_ml_score
def staff_query_history_add(request):
    if request.method == 'POST':
        user_id = int(request.session['user_id'])
        dam_id = int(request.POST.get('dam_id'))
        
        Unit_Weight = float(request.POST.get('Unit_Weight'))
        Cohesion  = float(request.POST.get('Cohesion'))
        Internal_Friction_Angle   = float(request.POST.get('Internal_Friction_Angle'))
        Slope_Angle  = float(request.POST.get('Slope_Angle'))
        Slope_Height  = float(request.POST.get('Slope_Height')) 
        Pore_Water_Pressure_Ratio  = float(request.POST.get('Pore_Water_Pressure_Ratio'))
        Reinforcement_Numeric  = float(request.POST.get('Reinforcement_Numeric'))
        Factor_of_Safety=0.0
        ############# ML PART ####################################
        input_data = [Unit_Weight,Cohesion,Internal_Friction_Angle ,
                      Slope_Angle,Slope_Height ,
                      Pore_Water_Pressure_Ratio,Reinforcement_Numeric]
        data_file_path = os.path.join(BASE_DIR, 'dataset/slope_stability_dataset.csv')
        result = get_ml_score(data_file_path, input_data)
        Factor_of_Safety=float(result)
        
       
        ##########################################
        dt = datetime.today().strftime('%Y-%m-%d')
        tm = datetime.today().strftime('%H:%M:%S')
        result = f'Result analysed ={Factor_of_Safety}'

        qh_obj = staff_query(
            user_id=user_id, dam_id=dam_id, Unit_Weight=Unit_Weight,
            Cohesion=Cohesion, Internal_Friction_Angle=Internal_Friction_Angle,
            Slope_Angle=Slope_Angle,Slope_Height=Slope_Height,
            Pore_Water_Pressure_Ratio=Pore_Water_Pressure_Ratio, 
            Reinforcement_Numeric=Reinforcement_Numeric,
            Factor_of_Safety=Factor_of_Safety, dt=dt, tm=tm
            )
        qh_obj.save()
        dam_list = dam_master.objects.all()
        context = {'msg': result, 'dam_list':dam_list}
        return render(request, 'myapp/staff_query_history_add.html',context)

    else:
        dam_list = dam_master.objects.all()
        context = {'dam_list':dam_list}
        return render(request, 'myapp/staff_query_history_add.html', context)

def staff_query_history_view(request):
    user_id = int(request.session['user_id'])
    dm_l = staff_query.objects.filter(user_id=user_id)
    dam_list = dam_master.objects.all()
    st_list = staff_details.objects.all()    
    context = {'dataset_list':dm_l,'dam_list':dam_list, 'staff_list':st_list}
    return render(request, './myapp/staff_query_history_view.html',context)



##################################################################
########################################UN USED ####################
from .models import user_details

def user_login_check(request):
    if request.method == 'POST':
        uname = request.POST.get('uname')
        passwd = request.POST.get('passwd')

        ul = user_login.objects.filter(uname=uname, passwd=passwd, u_type='user')
        print(len(ul))
        if len(ul) == 1:
            request.session['user_id'] = ul[0].id
            request.session['user_name'] = ul[0].uname
            context = {'uname': request.session['user_name']}
            #send_mail('Login','welcome'+uname,uname)
            return render(request, 'myapp/user_home.html',context)
        else:
            context = {'msg': 'Invalid Credentials'}
            return render(request, 'myapp/user_login.html',context)
    else:
        return render(request, 'myapp/user_login.html')

def user_home(request):

    context = {'uname':request.session['user_name']}
    return render(request,'./myapp/user_home.html',context)
    #send_mail("heoo", "hai", 'snehadavisk@gmail.com')

def user_details_add(request):
    if request.method == 'POST':

        fname = request.POST.get('fname')
        lname = request.POST.get('lname')

        gender = request.POST.get('gender')
        age = request.POST.get('age')
        addr = request.POST.get('addr')
        pin = request.POST.get('pin')
        email = request.POST.get('email')
        contact = request.POST.get('contact')
        password = request.POST.get('pwd')
        uname=email
        #status = "new"

        ul = user_login(uname=uname, passwd=password, u_type='user')
        ul.save()
        user_id = user_login.objects.all().aggregate(Max('id'))['id__max']

        ud = user_details(user_id=user_id,fname=fname, lname=lname, gender=gender, age=age,addr=addr, pin=pin, contact=contact, email=email )
        ud.save()

        print(user_id)
        context = {'msg': 'User Registered'}
        return render(request, 'myapp/user_login.html',context)

    else:
        return render(request, 'myapp/user_details_add.html')

def user_changepassword(request):
    if request.method == 'POST':
        uname = request.session['user_name']
        new_password = request.POST.get('new_password')
        current_password = request.POST.get('current_password')
        print("username:::" + uname)
        print("current_password" + str(current_password))

        try:

            ul = user_login.objects.get(uname=uname, passwd=current_password)

            if ul is not None:
                ul.passwd = new_password  # change field
                ul.save()
                context = {'msg':'Password Changed Successfully'}
                return render(request, './myapp/user_changepassword.html',context)
            else:
                context = {'msg': 'Password Not Changed'}
                return render(request, './myapp/user_changepassword.html', context)
        except user_login.DoesNotExist:
            context = {'msg': 'Password Not Changed'}
            return render(request, './myapp/user_changepassword.html', context)
    else:
        return render(request, './myapp/user_changepassword.html')



def user_logout(request):
    try:
        del request.session['user_name']
        del request.session['user_id']
    except:
        return user_login_check(request)
    else:
        return user_login_check(request)



