
from django.urls import path
from server import views

urlpatterns = [
    path('', views.home),

    path('academic-year/', views.academic_year),
    path('academic-yearupdate/<int:academic_year_id>/', views.update_academic_year),
    path('academic-yeardelete/<int:academic_year_id>/', views.delete_academic_year),

    path('financial-year/', views.financial_year),
    path('financial-yearupdate/<int:financial_year_id>/', views.update_financial_year),
    path('financial-yeardelete/<int:financial_year_id>/', views.delete_financial_year),

    path('university/', views.university),
    path('universityupdate/<int:university_id>/', views.update_university),
    path('universitydelete/<int:university_id>/', views.delete_university),

    path('college/', views.college),
    path('collegeupdate/<int:college_id>/', views.update_college),  
    path('collegedelete/<int:college_id>/', views.delete_college),

    path('users/', views.users),
    path('usersupdate/<int:user_id>/', views.update_user),
    path('usersdelete/<int:user_id>/', views.delete_user),

   
    path('programme/', views.programme),
    path('programmedelete/<int:programme_id>/', views.delete_programme),
    path('programmeupdate/<int:programme_id>/', views.update_programme),

    path('specialization/', views.specialization),
    path('specializationdelete/<int:specialization_id>/', views.delete_specialization),
    path('specializationupdate/<int:specialization_id>/', views.update_specialization),

    path('category/', views.category),
    path('categorydelete/<int:category_id>/', views.delete_category),
    path('categoryupdate/<int:category_id>/', views.update_category),

    path('technology/', views.technology),
    path('technologydelete/<int:technology_id>/', views.delete_technology),
    path('technologyupdate/<int:technology_id>/', views.update_technology),

    path('enquiry/', views.enquiry),
    path('enquiryupdate/<int:enquiry_id>/', views.update_enquiry),
    path('enquirydelete/<int:enquiry_id>/', views.delete_enquiry),


    path('enquiryfollowup/<int:enquiry_id>/', views.enquiryfollowup),
    path('enquiryfollowupupdate/<int:enquiryfollowup_id>/', views.update_enquiryfollowup),
    path('enquiryfollowupdelete/<int:enquiryfollowup_id>/', views.delete_enquiryfollowup),


    path('admission/', views.admission),
    path('admissiondelete/<int:admission_id>/', views.delete_admission),
    path('admissionupdate/<int:admission_id>/', views.update_admission),


    path('batches/', views.batches),
    path('assign_faculty/<int:bat_id>/', views.assign_faculty),
    path('update_assign_faculty/<int:assignment_id>/', views.update_assign_faculty),
    path('delete_assign_faculty/<int:assignment_id>/', views.delete_assign_faculty),


    path('project_discussion/<int:bat_id>/', views.project_discussion),
    path('accept_project_discussion/<int:project_id>/', views.accept_project_discussion),
    path('reject_project_discussion/<int:project_id>/', views.reject_project_discussion),

    path('projectdocument/<int:project_id>/', views.project_document),

    path('backlog/<int:project_id>/', views.backlog),
    path('backlogupdate/<int:backlog_id>/', views.update_backlog),
    path('backlogdelete/<int:backlog_id>/', views.delete_backlog),

    path('sprint/<int:project_id>/', views.sprint),
    path('sprintdelete/<int:sprint_id>/', views.sprintdelete),
    path('sprintcomplete/<int:sprint_id>/', views.sprintcomplete),
    path('sprintremark/<int:sprint_id>/', views.sprintremark),


    path('dailytask/<int:project_id>/', views.dailytask),
    path('dailytaskcomplete/<int:dailytask_id>/', views.dailytaskcomplete),
    path('dailytaskremark/<int:dailytask_id>/', views.dailytaskremark),

    path('fees/', views.fees),
    path('feesupdate/<int:fee_id>/', views.update_fee),
    path('feesdelete/<int:fee_id>/', views.delete_fee),

      path('roles/', views.roles),
    path('rolesupdate/<int:role_id>/', views.update_role),
    path('rolesdelete/<int:role_id>/', views.delete_role),


    path('screens/', views.screens),
    path('role-screens/<int:role_id>/', views.role_screens),

    
    path('user-role-mapping/', views.save_user_role_mapping),
    path('user-role-mapping-list/', views.user_role_mapping_list),
    path('user-role-mapping-edit/<int:user_id>/', views.edit_user_role_mapping),
    path('user-role-mapping-delete/<int:user_id>/', views.delete_user_role_mapping),

    path('dailylog/', views.dailylog),
    path('dailylogupdate/<int:dailylog_id>/', views.update_dailylog),
    path('dailylogdelete/<int:dailylog_id>/', views.delete_dailylog)



    
]