from django.contrib import admin
from .models import AuthUserModel,DepartmentModel,EmployeeModel

admin.site.register([AuthUserModel,DepartmentModel,EmployeeModel])