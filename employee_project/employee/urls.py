
from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path('Home/',Home,name='Home'),
    
    path('',Register,name='Register'),
    path('Log_In/',Log_In,name='Log_In'),
    path('Change_password/',Change_password,name='Change_password'),
    path('Log_Out/',Log_Out,name='Log_Out'),
    
    path('Department_List/',Department_List,name='Department_List'),
    path('Add_Department/',Add_Department,name='Add_Department'),
    path('Edit_Department/<int:id>/',Edit_Department,name='Edit_Department'),
    path('Delete_Department/<int:id>/',Delete_Department,name='Delete_Department'),
    
    path('Employee_List/',Employee_List,name='Employee_List'),
    path('Add_Employee/',Add_Employee,name='Add_Employee'),
    path('Edit_Employee/<int:id>/',Edit_Employee,name='Edit_Employee'),
    path('Delete_Employee/<int:id>/',Delete_Employee,name='Delete_Employee'),
]