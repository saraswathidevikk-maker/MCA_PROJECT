from django.db import models

# Create your models here.
# Tables
# --------------

# 1. user_login - id, uname, passwd, u_type
# 2. dam_master - id, dam_name, location, description, dt, status
# 3. category_settings - id, category_name
# 4. pic_pool - id, category_id, pic_path
# 5. dam_pic_history - id, dam_id, pic_path, category_result, dt, tm, status
# 6. staff_details - id, user_id, fname, lname, designation, gender, email, contact, status
# 7. feedback_ id, user_id, msg, dt, tm, status
# 8. staff_query - id, user_id, Unit_Weight,Cohesion,Internal_Friction_Angle ,Slope_Angle,Slope_Height ,Pore_Water_Pressure_Ratio,Reinforcement_Numeric,Factor_of_Safety, dt, tm


# 1. user_login - id, uname, passwd, u_type

class user_login(models.Model):
    uname = models.CharField(max_length=100)
    passwd = models.CharField(max_length=25)
    u_type = models.CharField(max_length=10)

    def __str__(self):
        return self.uname

# 2. dam_master - id, dam_name, location, description, dt, status
class dam_master(models.Model):
    #id
    dam_name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    description = models.CharField(max_length=500)
    dt = models.CharField(max_length=30)
    status = models.CharField(max_length=30)

# 3. category_settings - id, category_name
class category_settings(models.Model):
    #id
    category_name = models.CharField(max_length=100)

# 4. pic_pool - id, category_id, pic_path
class pic_pool(models.Model):
    #id
    category_id = models.IntegerField()
    pic_path = models.CharField(max_length=300)

# 5. dam_pic_history - id, dam_id, pic_path, category_result, dt, tm, status
class dam_pic_history(models.Model):
    #id
    dam_id = models.IntegerField()
    pic_path = models.CharField(max_length=300) 
    # category_result = models.CharField(max_length=100)
    dt = models.CharField(max_length=30)
    tm = models.CharField(max_length=30)
    status = models.CharField(max_length=30)

# 6. staff_details - id, user_id, fname, lname, designation, gender, email, contact, status
class staff_details(models.Model):
    #id
    user_id =models.IntegerField()
    fname = models.CharField(max_length=100)
    lname = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    gender = models.CharField(max_length=30)
    email = models.CharField(max_length=300)
    contact = models.CharField(max_length=30)
    status = models.CharField(max_length=30)

# 7. feedback_ id, user_id, msg, dt, tm, status
class feedback(models.Model):
    #id
    user_id = models.IntegerField()
    msg = models.CharField(max_length=500)
    dt = models.CharField(max_length=30)
    tm = models.CharField(max_length=30)
    status = models.CharField(max_length=30)

# 8. staff_query - id, user_id, dam_id, Unit_Weight,Cohesion,Internal_Friction_Angle ,Slope_Angle,Slope_Height ,Pore_Water_Pressure_Ratio,Reinforcement_Numeric,Factor_of_Safety, dt, tm
class staff_query(models.Model):
    user_id = models.IntegerField()
    dam_id = models.IntegerField()
    Unit_Weight = models.FloatField()
    Cohesion = models.FloatField()
    Internal_Friction_Angle = models.FloatField() 
    Slope_Angle = models.FloatField()
    Slope_Height  = models.FloatField()
    Pore_Water_Pressure_Ratio = models.FloatField()
    Reinforcement_Numeric = models.FloatField()
    Factor_of_Safety = models.FloatField()
    dt = models.CharField(max_length=30)
    tm = models.CharField(max_length=30)


#####################
class user_details(models.Model):
    user_id = models.IntegerField()
    fname = models.CharField(max_length=100)
    lname = models.CharField(max_length=200)
    gender = models.CharField(max_length=25)
    age = models.IntegerField()
    addr = models.CharField(max_length=500)
    pin = models.IntegerField()
    contact = models.IntegerField()
    email = models.CharField(max_length=25)

    def __str__(self):
        return self.fname

