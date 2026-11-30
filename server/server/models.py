from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class tbl_academicyear(models.Model):
    academicyear_name = models.CharField(max_length=100)
    academicyear_startdate = models.DateField()
    academicyear_enddate = models.DateField()


class tbl_financialyear(models.Model):
    financialyear_name = models.CharField(max_length=100)
    financialyear_startdate = models.DateField()
    financialyear_enddate = models.DateField()

class tbl_university(models.Model):
    university_name = models.CharField(max_length=100)

class tbl_college(models.Model):
    college_name = models.CharField(max_length=100)
    university = models.ForeignKey(tbl_university, on_delete=models.CASCADE)
    college_address = models.TextField()
    college_isautonomous = models.BooleanField(default=False)


class tbl_program(models.Model):
    program_name = models.CharField(max_length=100)

class tbl_specialization(models.Model):
    specialization_name = models.CharField(max_length=100)
    program = models.ForeignKey(tbl_program,on_delete=models.CASCADE)

class tbl_category(models.Model):
    category_name = models.CharField(max_length=100)

class tbl_technology(models.Model):
    technology_name = models.CharField(max_length=100)

class tbl_user(models.Model):
    user_employeecode = models.CharField(max_length=30, unique=True)
    user_name = models.CharField(max_length=150)
    user_email = models.EmailField(max_length=150, unique=True)
    user_mobile = models.CharField(max_length=20)
    user_password = models.CharField(max_length=128)

class tbl_role(models.Model):
    role_name = models.CharField(max_length=100)

class tbl_screen(models.Model):
    screen_code = models.CharField(max_length=100)
    screen_name = models.CharField(max_length=150)
    screen_module = models.CharField(max_length=100)


class tbl_userrole(models.Model):
    user = models.ForeignKey(tbl_user, on_delete=models.CASCADE)
    role = models.ForeignKey(tbl_role, on_delete=models.CASCADE)


class tbl_rolescreen(models.Model):
    role = models.ForeignKey(tbl_role, on_delete=models.CASCADE)
    screen = models.ForeignKey(tbl_screen, on_delete=models.CASCADE)


class tbl_userscreen(models.Model):
    user = models.ForeignKey(tbl_user, on_delete=models.CASCADE)
    screen = models.ForeignKey(tbl_screen, on_delete=models.CASCADE)



class tbl_fees(models.Model):
    fee_amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(tbl_category, on_delete=models.CASCADE)
    financial_year = models.ForeignKey(tbl_financialyear, on_delete=models.CASCADE)
    technology = models.ForeignKey(tbl_technology, on_delete=models.CASCADE)
    program = models.ForeignKey(tbl_program, on_delete=models.CASCADE)

class tbl_enquiry(models.Model):
    enquiry_date = models.DateField()
    enquiry_studentname = models.CharField(max_length=150)
    enquiry_mobile = models.CharField(max_length=20)
    enquiry_address = models.TextField()
    enquiry_details = models.TextField()
    enquiry_educationtype = models.CharField(max_length=100)
    enquiry_schoolname = models.CharField(max_length=150, null=True)
    enquiry_schoolclass = models.CharField(max_length=30, null=True)
    enquiry_qualification = models.CharField(max_length=150, null=True)
    enquiry_status = models.CharField(max_length=100, default='open')
    category = models.ForeignKey(tbl_category, on_delete=models.CASCADE)
    college = models.ForeignKey(tbl_college, on_delete=models.CASCADE, null=True)
    programme = models.ForeignKey(tbl_program, on_delete=models.CASCADE, null=True)
    specialization = models.ForeignKey(tbl_specialization, on_delete=models.CASCADE, null=True)


class tbl_enquiryfollowup(models.Model):
    enquiry = models.ForeignKey(tbl_enquiry, on_delete=models.CASCADE)
    enquiryfollowup_date = models.DateField()
    enquiryfollowup_nextdate = models.DateField()
    enquiryfollowup_details = models.TextField()
    enquiryfollowup_status = models.IntegerField(default=0)


class tbl_batch(models.Model):
    batch_code=models.CharField(max_length=30,unique=True)
    batch_type=models.CharField(max_length=30)
    batch_status=models.CharField(max_length=30,null=True)
    category = models.ForeignKey(tbl_category, on_delete=models.CASCADE)
    technology = models.ForeignKey(tbl_technology, on_delete=models.CASCADE)

class tbl_admission(models.Model):
    admission_regno = models.CharField(max_length=30,unique=True)
    enquiry = models.ForeignKey(tbl_enquiry,on_delete=models.CASCADE,null=True)
    batch = models.ForeignKey(tbl_batch,on_delete=models.CASCADE)
    admission_studentname = models.CharField(max_length=150)
    admission_photo = models.FileField(upload_to="Assets/UserDocs")
    admission_dob = models.DateField()
    admission_gender = models.CharField(max_length=20)
    admission_parentname = models.CharField(max_length=150)
    admission_mobile = models.CharField(max_length=20)
    admission_alternatemobile = models.CharField(max_length=20)
    admission_address = models.TextField()
    admission_pincode = models.CharField(max_length=10)
    admission_date = models.DateField()
    admission_educationtype = models.CharField(max_length=20)
    college = models.ForeignKey(tbl_college, on_delete=models.CASCADE, null=True)
    program = models.ForeignKey(tbl_program, on_delete=models.CASCADE, null=True)
    specialization = models.ForeignKey(tbl_specialization, on_delete=models.CASCADE, null=True)
    admission_schoolname = models.CharField(max_length=200, null=True)
    admission_schoolclass = models.CharField(max_length=30, null=True)
    admission_qualification = models.CharField(max_length=150, null=True)


class tbl_facultyassignment(models.Model):
    batch=models.ForeignKey(tbl_batch,on_delete=models.CASCADE)
    user=models.ForeignKey(tbl_user,on_delete=models.CASCADE)

class tbl_project(models.Model):
    project_title=models.CharField(max_length=150)
    project_description=models.TextField()
    project_abstract=models.FileField(upload_to="Assets/UserDocs")
    project_usecasediagram=models.FileField(upload_to="Assets/UserDocs")
    project_status=models.CharField(max_length=30,default='pending')
    batch=models.ForeignKey(tbl_batch,on_delete=models.CASCADE)

class tbl_projectdocument(models.Model):
    project=models.ForeignKey(tbl_project,on_delete=models.CASCADE)
    projectdocument_name = models.CharField(max_length=150)
    projectdocument_path = models.FileField(upload_to="Assets/UserDocs")

class tbl_backlog(models.Model):
    backlog_title=models.CharField(max_length=150)
    backlog_description=models.TextField()
    backlog_estimatedhours=models.DecimalField(max_digits=10, decimal_places=2)
    backlog_status=models.CharField(max_length=30,default='pending')
    project=models.ForeignKey(tbl_project,on_delete=models.CASCADE)


class tbl_sprint(models.Model):
    sprint_name=models.CharField(max_length=150)
    sprint_date=models.DateField()
    sprint_status=models.CharField(max_length=30,default='pending')
    sprint_remark=models.CharField(max_length=500,null=True)
    project=models.ForeignKey(tbl_project,on_delete=models.CASCADE)

class tbl_sprintbacklog(models.Model):
    sprint=models.ForeignKey(tbl_sprint,on_delete=models.CASCADE)
    backlog=models.ForeignKey(tbl_backlog,on_delete=models.CASCADE)

class tbl_dailytask(models.Model):
    dailytask_date=models.DateField()
    dailytask_estimatedhours=models.DecimalField(max_digits=10, decimal_places=2)
    dailytask_description=models.TextField()
    backlog=models.ForeignKey(tbl_backlog,on_delete=models.CASCADE)
    project=models.ForeignKey(tbl_project,on_delete=models.CASCADE)
    dailytask_status=models.CharField(max_length=30,default='pending')
    dailytask_remark=models.CharField(max_length=500,null=True)


class tbl_dailylog(models.Model):
    dailylog_date = models.DateField()
    dailylog_intime = models.TimeField()
    dailylog_outtime = models.TimeField()
    dailylog_remark = models.TextField()
    dailylog_progress = models.IntegerField(default=0,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100)
        ]
    )
    admission=models.ForeignKey(tbl_admission, on_delete=models.CASCADE)
    batch=models.ForeignKey(tbl_batch, on_delete=models.CASCADE)