from django.db import models
from django.contrib.auth.models import AbstractUser


class AuthUserModel(AbstractUser):
    USER_TYPES = [
        ('Admin','Admin'),
        ('Employee','Employee'),
    ]
    user_types = models.CharField(choices=USER_TYPES,max_length=100,null=True)
    full_name = models.CharField(null=True)
    
    def __str__(self):
        return self.username
    
class DepartmentModel(models.Model):
    dept_name = models.CharField(max_length=100,null=True)
    description = models.TextField(null=True)
    
    def __str__(self):
        return self.dept_name
    
class EmployeeModel(models.Model):
      emp_user = models.OneToOneField(AuthUserModel,on_delete=models.CASCADE)
      name = models.CharField(max_length=100,null=True)
      designation = models.CharField(max_length=100,null=True)
      department = models.ForeignKey(DepartmentModel,on_delete=models.CASCADE,related_name='employee_user')
      image = models.ImageField(upload_to="picture",null=True)
      creted_by =models.ForeignKey(AuthUserModel,on_delete=models.CASCADE,related_name='employee_created_by')
      
      def __str__(self):
        return self.name
    


