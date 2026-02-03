from django.shortcuts import render,redirect
from .models import *
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.hashers import check_password
from django.contrib.auth.decorators import login_required
from django.contrib import messages



@login_required
def Home(req):
    return render(req,'auth/home.html')


def Register(req):
    if req.method == "POST":
        full_name = req.POST.get('full_name')
        username = req.POST.get('username')
        email = req.POST.get('email')
        password = req.POST.get('password')
        confirm_password = req.POST.get('confirm_password')
        
        if password == confirm_password:
            AuthUserModel.objects.create_user(
                full_name = full_name,
                username = username,
                email = email,
                password = password,
            )
            return redirect('Log_In')
    return render(req,'auth/register.html')


def Log_In(req):
    if req.method == "POST":
        username = req.POST.get('username')
        password = req.POST.get('password')
        
        user = authenticate(req,username=username,password=password)
        
        if user:
            login(req,user)
            return redirect('Home')
    return render(req,'auth/login.html')

def Change_password(req):
    current_user = req.user
    
    if req.method == "POST":
        old_Password = req.POST.get('old_Password')
        new_password = req.POST.get('new_password')
        confirm_new_password = req.POST.get('confirm_new_password')
        
        if new_password == confirm_new_password:
            if check_password(old_Password,current_user.password):
                current_user.set_password(new_password)
                current_user.save()
            
            return redirect('Log_In')
    return render(req,'auth/change_pass.html')

def Log_Out(req):
    logout(req)
    return redirect('Log_In')


def Department_List(req):
    dept_list = DepartmentModel.objects.all()
    
    return render(req,'d_model/departmentlist.html',{'dept_list':dept_list})


def Add_Department(req):
    if req.method == "POST":
        # dept_name = req.POST.get('dept_name'),
        # description = req.POST.get('description')
        DepartmentModel.objects.create(
            dept_name = req.POST.get('dept_name'),
            description = req.POST.get('description')
            # dept_name = dept_name,
            # description = description,
            
        )
        return redirect('Department_List')
    return render(req,'d_model/adddepartment.html')


def Edit_Department(req,id):
    dept_edit = DepartmentModel.objects.get(id=id)
    
    if req.method == "POST":
        dept_edit.dept_name = req.POST.get('dept_name')
        dept_edit.description = req.POST.get('description')
        dept_edit.save()
        
        return redirect('Department_List')
    return render(req,'d_model/adddepartment.html',{'dept_edit':dept_edit})


def Delete_Department(req,id):
    DepartmentModel.objects.get(id=id).delete()
    return redirect('Department_List')



def Employee_List(req):
    employee_list = EmployeeModel.objects.all()

    return render(req,'e_model/employeelist.html',{'employee_list':employee_list})


def Add_Employee(req):
    dept_list = DepartmentModel.objects.all()
    current_user = req.user
    
    if req.method == "POST":
        name = req.POST.get('name')
        username = req.POST.get('username')
        email = req.POST.get('email')
        designation = req.POST.get('designation')
        department_id = req.POST.get('department_id')
        image = req.FILES.get('image')
        
        user_exists = AuthUserModel.objects.filter(username=username).exists()
        department_get = DepartmentModel.objects.get(id=department_id)
        
        if user_exists:
            messages.warning(req,"alreaduy user exists")
            return redirect('Add_Employee')
        user = AuthUserModel.objects.create_user(
            username = username,
            password = "1234",
            email = email,
            user_types = 'Employee'
        )
        if user:
            EmployeeModel.objects.create(
                emp_user = user,
                name = name,
                designation = designation,
                department = department_get,
                image = image,
                creted_by = current_user,
            )
            
            return redirect('Employee_List')
    return render(req,'e_model/addemployee.html',{'dept_list':dept_list})
        


# def Edit_Employee(req,id):
#     dept_list = DepartmentModel.objects.all()
#     edit_employee = EmployeeModel.objects.get(id=id)
    
#     if req.method == "POST":
#         edit_employee.name = req.POST.get('name')
#         edit_employee.designation = req.POST.get('designation')
        
#         if req.FILES.get('image'):
#             edit_employee.image = req.FILES.get('image')
        
#         department_id = req.POST.get('department_id')
#         edit_employee.department_get = DepartmentModel.objects.get(id=department_id)
#         edit_employee.save()
        
#         # context = {'dept_list':dept_list,'edit_employee':edit_employee}
#         return redirect('Employee_List')
#     return render(req,'e_model/editemployee.html',{'dept_list':dept_list,'edit_employee':edit_employee})
    

def Edit_Employee(req, id):
    dept_list = DepartmentModel.objects.all()
    edit_employee = EmployeeModel.objects.get(id=id)
    
    if req.method == "POST":
        edit_employee.name = req.POST.get('name')
        edit_employee.designation = req.POST.get('designation')
        
        if req.FILES.get('image'):
            edit_employee.image = req.FILES.get('image')
        
        department_id = req.POST.get('department_id')
        edit_employee.department = DepartmentModel.objects.get(id=department_id)
        
        edit_employee.save()
        return redirect('Employee_List')

    return render(req,'e_model/editemployee.html',{'dept_list': dept_list, 'edit_employee': edit_employee})
    
    
def Delete_Employee(req,id):
    EmployeeModel.objects.get(id=id).delete()
    
    return redirect('Employee_List')