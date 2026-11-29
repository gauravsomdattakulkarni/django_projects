from django.contrib.auth.hashers import make_password, check_password
from django.db import models

class User(models.Model):
    user_id = models.AutoField(primary_key=True)
    email = models.CharField(max_length=255,null=True,blank=True,unique=True)
    password = models.CharField(max_length=255,null=True,blank=True)
    user_name = models.CharField(max_length=255,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def set_password(self,password):
        self.password = make_password(password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)

    class Meta:
        db_table = 'users'