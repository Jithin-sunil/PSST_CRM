from django.http import JsonResponse
from . models import *
from django.views.decorators.csrf import csrf_exempt
import uuid
from django.db import transaction
import json
from django.db.models import Count, Q
from django.utils import timezone
from datetime import date

@csrf_exempt

@csrf_exempt
def home(request):

    if request.method != 'GET':
        return JsonResponse({'error': 'GET method only allowed'}, status=405)

    today = timezone.localdate()

    # --------------------------------
    # 1. DASHBOARD SUMMARY CARDS
    # --------------------------------

    total_enquiries = tbl_enquiry.objects.count()

    total_admissions = tbl_admission.objects.count()

    # Students are stored as admission records
    total_students = tbl_admission.objects.count()

    # Active batches
    active_batches = tbl_batch.objects.filter(
        batch_status__iexact='active'
    ).count()

    # Pending follow-ups
    pending_followups = tbl_enquiryfollowup.objects.filter(
        enquiryfollowup_status__iexact='pending'
    ).count()

    # Faculty assigned through faculty assignment
    total_faculty = tbl_facultyassignment.objects.values(
        'user_id'
    ).distinct().count()

    total_projects = tbl_project.objects.count()

    completed_projects = tbl_project.objects.filter(
        project_status__iexact='completed'
    ).count()

    # --------------------------------
    # 2. MONTHLY ENQUIRY & ADMISSION
    # --------------------------------

    monthly_data = []

    for i in range(6, -1, -1):

        month = today.month - i
        year = today.year

        while month <= 0:
            month += 12
            year -= 1

        enquiry_count = tbl_enquiry.objects.filter(
            enquiry_date__year=year,
            enquiry_date__month=month
        ).count()

        admission_count = tbl_admission.objects.filter(
            admission_date__year=year,
            admission_date__month=month
        ).count()

        month_name = date(year, month, 1).strftime('%b')

        monthly_data.append({
            'month': month_name,
            'enquiries': enquiry_count,
            'admissions': admission_count
        })

    # --------------------------------
    # 3. PROJECT STATUS
    # --------------------------------

    accepted_projects = tbl_project.objects.filter(
        project_status__iexact='accepted'
    ).count()

    pending_projects = tbl_project.objects.filter(
        project_status__iexact='pending'
    ).count()

    rejected_projects = tbl_project.objects.filter(
        project_status__iexact='rejected'
    ).count()

    project_status = {
        'accepted': accepted_projects,
        'pending': pending_projects,
        'rejected': rejected_projects
    }

    # --------------------------------
    # 4. RECENT ENQUIRIES
    # --------------------------------

    recent_enquiries = []

    enquiries = tbl_enquiry.objects.order_by(
        '-enquiry_date'
    )[:5]

    for enquiry in enquiries:

        recent_enquiries.append({
            'enquiry_id': enquiry.enquiry_id,
            'name': enquiry.enquiry_studentname,
            'category': str(
                getattr(enquiry, 'category', '')
            ),
            'status': enquiry.enquiry_status
        })

    # --------------------------------
    # 5. RECENT ADMISSIONS
    # --------------------------------

    recent_admissions = []

    admissions = tbl_admission.objects.select_related(
        'batch'
    ).order_by('-admission_date')[:5]

    for admission in admissions:

        recent_admissions.append({
            'admission_id': admission.admission_id,
            'name': admission.admission_studentname,
            'batch_id': admission.batch.batch_code if admission.batch else None,
            'admission_date': (
                admission.admission_date.strftime('%d %b %Y')
                if admission.admission_date else None
            )
        })

    # --------------------------------
    # 6. FINAL DASHBOARD RESPONSE
    # --------------------------------

    return JsonResponse({

        'summary': {
            'total_enquiries': total_enquiries,
            'total_admissions': total_admissions,
            'total_students': total_students,
            'active_batches': active_batches,
            'pending_followups': pending_followups,
            'total_faculty': total_faculty,
            'total_projects': total_projects,
            'completed_projects': completed_projects
        },

        'monthly_overview': monthly_data,

        'project_status': project_status,

        'recent_enquiries': recent_enquiries,

        'recent_admissions': recent_admissions

    })


@csrf_exempt
def academic_year(request):
    if request.method == 'POST':
        from_date = request.POST.get('fromDate')
        to_date = request.POST.get('toDate')
        from_year = from_date.split('-')[0]
        to_year = to_date.split('-')[0]
        academicyear_name = f"{from_year} - {to_year}"

        academic_year_record_exists = tbl_academicyear.objects.filter(
            academicyear_startdate=from_date,
            academicyear_enddate=to_date,
        ).exists()
        if academic_year_record_exists:
            return JsonResponse({
                'error': 'Academic year already exists',
            }, status=400)

        academic_year_record = tbl_academicyear.objects.create(
            academicyear_startdate=from_date,
            academicyear_enddate=to_date,
            academicyear_name=academicyear_name,
        )
        return JsonResponse({
            'msg': 'Academic year created successfully',
        }, status=201)

    if request.method == 'GET':
        academic_year_data = list(
            tbl_academicyear.objects
            .values('id', 'academicyear_name', 'academicyear_startdate', 'academicyear_enddate')
            .order_by('academicyear_startdate')
        )
        return JsonResponse({'academicyearData': academic_year_data})

    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt

def delete_academic_year(request, academic_year_id):
    if request.method == 'DELETE':
        try:
            academic_year_record = tbl_academicyear.objects.get(id=academic_year_id)
            academic_year_record.delete()
            return JsonResponse({'msg': 'Academic year deleted successfully'}, status=200)
        except tbl_academicyear.DoesNotExist:
            return JsonResponse({'error': 'Academic year not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt

def update_academic_year(request, academic_year_id):
    if request.method == 'POST':
        try:
            academic_year_record = tbl_academicyear.objects.get(id=academic_year_id)
            from_date = request.POST.get('fromDate')
            to_date = request.POST.get('toDate')
            from_year = from_date.split('-')[0]
            to_year = to_date.split('-')[0]
            academicyear_name = f"{from_year} - {to_year}"

            academic_year_record.academicyear_startdate = from_date
            academic_year_record.academicyear_enddate = to_date
            academic_year_record.academicyear_name = academicyear_name
            academic_year_record.save()

            return JsonResponse({'msg': 'Academic year updated successfully'}, status=200)
        except tbl_academicyear.DoesNotExist:
            return JsonResponse({'error': 'Academic year not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt

def financial_year(request):
    if request.method == 'POST':
        from_date = request.POST.get('fromDate')
        to_date = request.POST.get('toDate')
        from_year = from_date.split('-')[0]
        to_year = to_date.split('-')[0]
        financialyear_name = f"{from_year} - {to_year}"
        financial_year_record_exists = tbl_financialyear.objects.filter(
            financialyear_startdate=from_date,
            financialyear_enddate=to_date,
        ).exists()
        if financial_year_record_exists:
            return JsonResponse({
                'error': 'Financial year already exists',
            }, status=400)
        
        financial_year_record = tbl_financialyear.objects.create(
            financialyear_startdate=from_date,
            financialyear_enddate=to_date,
            financialyear_name=financialyear_name,
        )
        return JsonResponse({
            'msg': 'Financial year created successfully',
        }, status=201)

    if request.method == 'GET':
        financial_year_data = list(
            tbl_financialyear.objects
            .values('id', 'financialyear_name', 'financialyear_startdate', 'financialyear_enddate')
            .order_by('financialyear_startdate')
        )
        return JsonResponse({'financialyearData': financial_year_data})

    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt

def delete_financial_year(request, financial_year_id):
    if request.method == 'DELETE':
        try:
            financial_year_record = tbl_financialyear.objects.get(id=financial_year_id)
            financial_year_record.delete()
            return JsonResponse({'msg': 'Financial year deleted successfully'}, status=200)
        except tbl_financialyear.DoesNotExist:
            return JsonResponse({'error': 'Financial year not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt

def update_financial_year(request, financial_year_id):
    if request.method == 'POST':
        try:
            financial_year_record = tbl_financialyear.objects.get(id=financial_year_id)
            from_date = request.POST.get('fromDate')
            to_date = request.POST.get('toDate')
            from_year = from_date.split('-')[0]
            to_year = to_date.split('-')[0]
            financialyear_name = f"{from_year} - {to_year}"

            financial_year_record.financialyear_startdate = from_date
            financial_year_record.financialyear_enddate = to_date
            financial_year_record.financialyear_name = financialyear_name
            financial_year_record.save()

            return JsonResponse({'msg': 'Financial year updated successfully'}, status=200)
        except tbl_financialyear.DoesNotExist:
            return JsonResponse({'error': 'Financial year not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def university(request):
    if request.method == 'POST':
        university_name = request.POST.get('universityName')
        university_record_exists = tbl_university.objects.filter(
            university_name=university_name,
        ).exists()
        if university_record_exists:
            return JsonResponse({
                'error': 'University already exists',
            }, status=400)
        university_record = tbl_university.objects.create(
            university_name=university_name,
        )
        return JsonResponse({
            'msg': 'University created successfully',
        }, status=201)

    if request.method == 'GET':
        university_data = list(
            tbl_university.objects
            .values('id', 'university_name')
            .order_by('university_name')
        )
        return JsonResponse({'universityData': university_data})

    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt

def delete_university(request, university_id):
    if request.method == 'DELETE':
        try:
            university_record = tbl_university.objects.get(id=university_id)
            university_record.delete()
            return JsonResponse({'msg': 'University deleted successfully'}, status=200)
        except tbl_university.DoesNotExist:
            return JsonResponse({'error': 'University not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt

def update_university(request, university_id):
    if request.method == 'POST':
        try:
            university_record = tbl_university.objects.get(id=university_id)
            university_name = request.POST.get('universityName')

            # Check for unique constraint
            if tbl_university.objects.filter(university_name=university_name).exclude(id=university_id).exists():
                return JsonResponse({'error': 'University name already exists'}, status=400)

            university_record.university_name = university_name
            university_record.save()

            return JsonResponse({'msg': 'University updated successfully'}, status=200)
        except tbl_university.DoesNotExist:
            return JsonResponse({'error': 'University not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def users(request):
    if request.method == 'POST':
        user_employeecode = request.POST.get('userEmployeecode')
        user_name = request.POST.get('userName')
        user_email = request.POST.get('userEmail')
        user_mobile = request.POST.get('userMobile')
        user_password = request.POST.get('userPassword')

        # Check for unique constraints
        if tbl_user.objects.filter(user_employeecode=user_employeecode).exists():
            return JsonResponse({'error': 'Employee code already exists'}, status=400)
        if tbl_user.objects.filter(user_email=user_email).exists():
            return JsonResponse({'error': 'Email already exists'}, status=400)

        user_record = tbl_user.objects.create(
            user_employeecode=user_employeecode,
            user_name=user_name,
            user_email=user_email,
            user_mobile=user_mobile,
            user_password=user_password
        )
        return JsonResponse({'msg': 'User created successfully'}, status=201)
    if request.method == 'GET':
        users_data = list(
            tbl_user.objects
            .values('id', 'user_employeecode', 'user_name', 'user_email', 'user_mobile')
            .order_by('user_name')
        )
        return JsonResponse({'usersData': users_data})

    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt

def delete_user(request, user_id):
    if request.method == 'DELETE':
        try:
            user_record = tbl_user.objects.get(id=user_id)
            user_record.delete()
            return JsonResponse({'msg': 'User deleted successfully'}, status=200)
        except tbl_user.DoesNotExist:
            return JsonResponse({'error': 'User not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt

def update_user(request, user_id):
    if request.method == 'POST':
        try:
            user_record = tbl_user.objects.get(id=user_id)
            user_employeecode = request.POST.get('userEmployeecode')
            user_name = request.POST.get('userName')
            user_email = request.POST.get('userEmail')
            user_mobile = request.POST.get('userMobile')
            user_password = request.POST.get('userPassword')

            if tbl_user.objects.filter(user_employeecode=user_employeecode).exclude(id=user_id).exists():
                return JsonResponse({'error': 'Employee code already exists'}, status=400)
            if tbl_user.objects.filter(user_email=user_email).exclude(id=user_id).exists():
                return JsonResponse({'error': 'Email already exists'}, status=400)

            user_record.user_employeecode = user_employeecode
            user_record.user_name = user_name
            user_record.user_email = user_email
            user_record.user_mobile = user_mobile
            user_record.user_password = user_password
            user_record.save()

            return JsonResponse({'msg': 'User updated successfully'}, status=200)
        except tbl_user.DoesNotExist:
            return JsonResponse({'error': 'User not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt

def fees(request):
    if request.method == 'POST':
        fee_amount = request.POST.get('feeAmount')
        category_id = tbl_category.objects.get(id=request.POST.get('categoryId'))
        financial_year_id = tbl_financialyear.objects.get(id=request.POST.get('financialYearId'))
        technology_id = tbl_technology.objects.get(id=request.POST.get('technologyId'))
        program_id = tbl_program.objects.get(id=request.POST.get('programId'))

        # Create a new fee record
        fee_record = tbl_fees.objects.create(
            fee_amount=fee_amount,
            category=category_id,
            financial_year=financial_year_id,
            technology=technology_id,
            program=program_id,
        )
        return JsonResponse({'msg': 'Fee created successfully'}, status=201)
    if request.method == 'GET':
        fees_data = list(
            tbl_fees.objects
            .values('id', 'fee_amount', 'category_id', 'financial_year_id', 'technology_id', 'program_id')
            .order_by('id')
        )
        return JsonResponse({'feesData': fees_data})

@csrf_exempt

def delete_fee(request, fee_id):
    if request.method == 'DELETE':
        try:
            fee_record = tbl_fees.objects.get(id=fee_id)
            fee_record.delete()
            return JsonResponse({'msg': 'Fee deleted successfully'}, status=200)
        except tbl_fees.DoesNotExist:
            return JsonResponse({'error': 'Fee not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt

def update_fee(request, fee_id):
    if request.method == 'POST':
        try:
            fee_record = tbl_fees.objects.get(id=fee_id)
            fee_amount = request.POST.get('feeAmount')
            category_id = tbl_category.objects.get(id=request.POST.get('categoryId'))
            financial_year_id = tbl_financialyear.objects.get(id=request.POST.get('financialYearId'))
            technology_id = tbl_technology.objects.get(id=request.POST.get('technologyId'))
            program_id = tbl_program.objects.get(id=request.POST.get('programId'))

            # Update the fee record
            fee_record.fee_amount = fee_amount
            fee_record.category_id = category_id
            fee_record.financial_year_id = financial_year_id
            fee_record.technology_id = technology_id
            fee_record.program_id = program_id
            fee_record.save()

            return JsonResponse({'msg': 'Fee updated successfully'}, status=200)
        except tbl_fees.DoesNotExist:
            return JsonResponse({'error': 'Fee not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)    

@csrf_exempt

def college(request):
    if request.method == 'POST':
        college_name = request.POST.get('collegeName')
        university_id = tbl_university.objects.get(id=request.POST.get('universityId'))
        college_address = request.POST.get('collegeAddress')
        college_isautonomous = request.POST.get('collegeIsAutonomous') == 'true'

        # Check for unique constraint
        if tbl_college.objects.filter(college_name=college_name).exists():
            return JsonResponse({'error': 'College name already exists'}, status=400)

        # Create a new college record
        college_record = tbl_college.objects.create(
            college_name=college_name,
            university=university_id,
            college_address=college_address,
            college_isautonomous=college_isautonomous,
        )
        return JsonResponse({'msg': 'College created successfully'}, status=201)

    if request.method == 'GET':
        colleges_data = list(
            tbl_college.objects
            .values('id', 'college_name', 'university_id', 'college_address', 'college_isautonomous')
            .order_by('college_name')
        )
        return JsonResponse({'collegesData': colleges_data})

    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt


def delete_college(request, college_id):
    if request.method == 'DELETE':
        try:
            college_record = tbl_college.objects.get(id=college_id)
            college_record.delete()
            return JsonResponse({'msg': 'College deleted successfully'}, status=200)
        except tbl_college.DoesNotExist:
            return JsonResponse({'error': 'College not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt

def update_college(request, college_id):
    if request.method == 'POST':
        try:
            college_record = tbl_college.objects.get(id=college_id)
            college_name = request.POST.get('collegeName')
            university_id = tbl_university.objects.get(id=request.POST.get('universityId'))
            college_address = request.POST.get('collegeAddress')
            college_isautonomous = request.POST.get('collegeIsAutonomous') == 'true'

            # Check for unique constraint
            if tbl_college.objects.filter(college_name=college_name).exclude(id=college_id).exists():
                return JsonResponse({'error': 'College name already exists'}, status=400)

            # Update the college record
            college_record.college_name = college_name
            college_record.university_id = university_id
            college_record.college_address = college_address
            college_record.college_isautonomous = college_isautonomous
            college_record.save()

            return JsonResponse({'msg': 'College updated successfully'}, status=200)
        except tbl_college.DoesNotExist:
            return JsonResponse({'error': 'College not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)








# PROGRAMME

@csrf_exempt
def programme(request):
    if request.method == 'POST':
        programme_name = request.POST.get('ProgrammeName')

        programme_record_exists = tbl_program.objects.filter(program_name=programme_name,).exists()

        if programme_record_exists:
            return JsonResponse({'error': 'Programme name already exists',}, status=400)

        programme_record = tbl_program.objects.create(program_name=programme_name,)

        return JsonResponse({'msg': 'Programme created successfully',}, status=201)

    if request.method == 'GET':
        programme_data = list(tbl_program.objects.values('id', 'program_name').order_by('program_name'))

        return JsonResponse({'ProgramData': programme_data})

    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def delete_programme(request, programme_id):
    if request.method == 'DELETE':
        try:
            programme_record = tbl_program.objects.get(id=programme_id)
            programme_record.delete()
            return JsonResponse({'msg': 'Programme deleted successfully'}, status=200)

        except tbl_program.DoesNotExist:
            return JsonResponse({'error': 'Programme not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def update_programme(request, programme_id):
    if request.method == 'POST':
        try:
            programme_record = tbl_program.objects.get(id=programme_id)

            programme_name = request.POST.get('ProgrammeName')

            programme_record_exists = tbl_program.objects.filter(program_name=programme_name,).exclude(id=programme_id).exists()

            if programme_record_exists:
                return JsonResponse({'error': 'Programme name already exists',}, status=400)

            programme_record.program_name = programme_name
            programme_record.save()

            return JsonResponse({'msg': 'Programme updated successfully'}, status=200)

        except tbl_program.DoesNotExist:
            return JsonResponse({'error': 'Programme not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)


# SPECIALIZATION

@csrf_exempt
def specialization(request):
    if request.method == 'POST':
        specialization_name = request.POST.get('SpecializationName')
        program = tbl_program.objects.get(id=request.POST.get('SelectProgram'))

        specialization_record_exists = tbl_specialization.objects.filter(specialization_name=specialization_name,program=program,).exists()

        if specialization_record_exists:
            return JsonResponse({'error': 'Specialization already exists',}, status=400)

        specialization_record = tbl_specialization.objects.create(specialization_name=specialization_name,program=program,)

        return JsonResponse({'msg': 'Specialization created successfully',}, status=201)

    if request.method == 'GET':
        specialization_data = list(tbl_specialization.objects.values('id', 'specialization_name', 'program_id', 'program__program_name').order_by('specialization_name'))
        return JsonResponse({'SpecializationData': specialization_data})

    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def delete_specialization(request, specialization_id):
    if request.method == 'DELETE':
        try:
            specialization_record = tbl_specialization.objects.get(id=specialization_id)
            specialization_record.delete()
            return JsonResponse({'msg': 'Specialization deleted successfully'}, status=200)

        except tbl_specialization.DoesNotExist:
            return JsonResponse({'error': 'Specialization not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def update_specialization(request, specialization_id):
    if request.method == 'POST':
        try:
            specialization_record = tbl_specialization.objects.get(id=specialization_id)

            specialization_name = request.POST.get('SpecializationName')
            program = tbl_program.objects.get(id=request.POST.get('SelectProgram'))

            specialization_record_exists = tbl_specialization.objects.filter(specialization_name=specialization_name,program=program,).exclude(id=specialization_id).exists()

            if specialization_record_exists:
                return JsonResponse({'error': 'Specialization already exists',}, status=400)

            specialization_record.specialization_name = specialization_name
            specialization_record.program = program
            specialization_record.save()

            return JsonResponse({'msg': 'Specialization updated successfully'}, status=200)

        except tbl_specialization.DoesNotExist:
            return JsonResponse({'error': 'Specialization not found'}, status=404)

        except tbl_program.DoesNotExist:
            return JsonResponse({'error': 'Programme not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)


# CATEGORY

@csrf_exempt
def category(request):
    if request.method == 'POST':
        category_name = request.POST.get('CategoryName')

        category_record_exists = tbl_category.objects.filter(category_name=category_name,).exists()

        if category_record_exists:
            return JsonResponse({'error': 'Category already exists',}, status=400)

        category_record = tbl_category.objects.create(category_name=category_name,)

        return JsonResponse({'msg': 'Category created successfully',}, status=201)

    if request.method == 'GET':
        category_data = list(tbl_category.objects.values('id', 'category_name').order_by('category_name'))
        return JsonResponse({'CategoryData': category_data})

    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def delete_category(request, category_id):
    if request.method == 'DELETE':
        try:
            category_record = tbl_category.objects.get(id=category_id)
            category_record.delete()
            return JsonResponse({'msg': 'Category deleted successfully'}, status=200)

        except tbl_category.DoesNotExist:
            return JsonResponse({'error': 'Category not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def update_category(request, category_id):
    if request.method == 'POST':
        try:
            category_record = tbl_category.objects.get(id=category_id)
            category_name = request.POST.get('CategoryName')

            category_record_exists = tbl_category.objects.filter(category_name=category_name,).exclude(id=category_id).exists()

            if category_record_exists:
                return JsonResponse({'error': 'Category already exists',}, status=400)

            category_record.category_name = category_name
            category_record.save()

            return JsonResponse({'msg': 'Category updated successfully',}, status=200)

        except tbl_category.DoesNotExist:
            return JsonResponse({'error': 'Category not found',}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)

# TECHNOLOGY

@csrf_exempt
def technology(request):
    if request.method == 'POST':
        technology_name = request.POST.get('TechnologyName')

        technology_record_exists = tbl_technology.objects.filter(technology_name=technology_name,).exists()

        if technology_record_exists:
            return JsonResponse({'error': 'Technology already exists',}, status=400)

        technology_record = tbl_technology.objects.create(technology_name=technology_name,)

        return JsonResponse({'msg': 'Technology created successfully',}, status=201)

    if request.method == 'GET':
        technology_data = list(tbl_technology.objects.values('id', 'technology_name').order_by('technology_name'))
        return JsonResponse({'TechnologyData': technology_data})

    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def delete_technology(request, technology_id):
    if request.method == 'DELETE':
        try:
            technology_record = tbl_technology.objects.get(id=technology_id)
            technology_record.delete()
            return JsonResponse({'msg': 'Technology deleted successfully'}, status=200)

        except tbl_technology.DoesNotExist:
            return JsonResponse({'error': 'Technology not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def update_technology(request, technology_id):
    if request.method == 'POST':
        try:
            technology_record = tbl_technology.objects.get(id=technology_id)
            technology_name = request.POST.get('TechnologyName')

            technology_record_exists = tbl_technology.objects.filter(technology_name=technology_name,).exclude(id=technology_id).exists()

            if technology_record_exists:
                return JsonResponse({'error': 'Technology already exists',}, status=400)

            technology_record.technology_name = technology_name
            technology_record.save()

            return JsonResponse({'msg': 'Technology updated successfully',}, status=200)

        except tbl_technology.DoesNotExist:
            return JsonResponse({'error': 'Technology not found',}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)





#enquiry
@csrf_exempt
def enquiry(request):

    if request.method == 'POST':

        try:
            enquiry_date = request.POST.get("enquiryDate")
            student_name = request.POST.get('studentName')
            student_mobile = request.POST.get('studentMobile')
            student_address = request.POST.get('studentAddress')
            enquiry_details = request.POST.get('enquiryDetails')
            enquiry_educationtype = request.POST.get('educationType')

            category = tbl_category.objects.get(
                id=request.POST.get('categoryId')
            )

            # Default values
            college = None
            programme = None
            specialization = None
            enquiry_schoolname = None
            enquiry_schoolclass = None
            enquiry_qualification = None

            # College
            if enquiry_educationtype == 'College':

                college = tbl_college.objects.get(
                    id=request.POST.get('collegeId')
                )

                programme = tbl_program.objects.get(
                    id=request.POST.get('programmeId')
                )

                specialization = tbl_specialization.objects.get(
                    id=request.POST.get('specializationId')
                )

            # School
            elif enquiry_educationtype == 'School':

                enquiry_schoolname = request.POST.get('schoolName')
                enquiry_schoolclass = request.POST.get('schoolClass')

            # Other
            elif enquiry_educationtype == 'Other':

                enquiry_qualification = request.POST.get('qualification')

            else:
                return JsonResponse(
                    {'error': 'Invalid education type'},
                    status=400
                )

            enquiry_data_exists = tbl_enquiry.objects.filter(
                enquiry_studentname=student_name,
                enquiry_mobile=student_mobile,
                enquiry_details=enquiry_details
            ).exists()

            if enquiry_data_exists:
                return JsonResponse(
                    {'error': 'Enquiry already exists'},
                    status=400
                )

            tbl_enquiry.objects.create(
                enquiry_date=enquiry_date,
                enquiry_studentname=student_name,
                enquiry_mobile=student_mobile,
                enquiry_address=student_address,
                enquiry_details=enquiry_details,
                enquiry_educationtype=enquiry_educationtype,
                enquiry_schoolname=enquiry_schoolname,
                enquiry_schoolclass=enquiry_schoolclass,
                enquiry_qualification=enquiry_qualification,
                category=category,
                college=college,
                programme=programme,
                specialization=specialization
            )

            return JsonResponse(
                {'message': 'Enquiry added successfully'},
                status=201
            )

        except tbl_category.DoesNotExist:
            return JsonResponse({'error': 'Category not found'}, status=404)

        except tbl_college.DoesNotExist:
            return JsonResponse({'error': 'College not found'}, status=404)

        except tbl_program.DoesNotExist:
            return JsonResponse({'error': 'Programme not found'}, status=404)

        except tbl_specialization.DoesNotExist:
            return JsonResponse({'error': 'Specialization not found'}, status=404)

    elif request.method == 'GET':

        enquiry_data = list(
            tbl_enquiry.objects
            .values(
                'id',
                'enquiry_date',
                'enquiry_studentname',
                'enquiry_mobile',
                'enquiry_address',
                'enquiry_details',
                'enquiry_educationtype',
                'enquiry_schoolname',
                'enquiry_schoolclass',
                'enquiry_qualification',
                'enquiry_status',
                'category_id',
                'college_id',
                'programme_id',
                'specialization_id'
            )
            .order_by('-id')
        )

        return JsonResponse({'enquiryData': enquiry_data})

    return JsonResponse(
        {'error': 'Method not allowed'},
        status=405
    )

@csrf_exempt
def update_enquiry(request, enquiry_id):

    if request.method == 'POST':

        try:
            enquiry_record = tbl_enquiry.objects.get(id=enquiry_id)

            enquiry_educationtype = request.POST.get('educationType')

            # Default values
            college = None
            programme = None
            specialization = None
            enquiry_schoolname = None
            enquiry_schoolclass = None
            enquiry_qualification = None

            # College
            if enquiry_educationtype == 'College':

                college = tbl_college.objects.get(
                    id=request.POST.get('collegeId')
                )

                programme = tbl_program.objects.get(
                    id=request.POST.get('programmeId')
                )

                specialization = tbl_specialization.objects.get(
                    id=request.POST.get('specializationId')
                )

            # School
            elif enquiry_educationtype == 'School':

                enquiry_schoolname = request.POST.get('schoolName')
                enquiry_schoolclass = request.POST.get('schoolClass')

            # Other
            elif enquiry_educationtype == 'Other':

                enquiry_qualification = request.POST.get('qualification')

            else:
                return JsonResponse(
                    {'error': 'Invalid education type'},
                    status=400
                )

            category = tbl_category.objects.get(
                id=request.POST.get('categoryId')
            )

            enquiry_record.enquiry_date = request.POST.get("enquiryDate")
            enquiry_record.enquiry_studentname = request.POST.get('studentName')
            enquiry_record.enquiry_mobile = request.POST.get('studentMobile')
            enquiry_record.enquiry_address = request.POST.get('studentAddress')
            enquiry_record.enquiry_details = request.POST.get('enquiryDetails')
            enquiry_record.enquiry_educationtype = enquiry_educationtype

            enquiry_record.enquiry_schoolname = enquiry_schoolname
            enquiry_record.enquiry_schoolclass = enquiry_schoolclass
            enquiry_record.enquiry_qualification = enquiry_qualification

            enquiry_record.category = category
            enquiry_record.college = college
            enquiry_record.programme = programme
            enquiry_record.specialization = specialization

            enquiry_record.save()

            return JsonResponse(
                {'message': 'Enquiry updated successfully'},
                status=200
            )

        except tbl_enquiry.DoesNotExist:
            return JsonResponse({'error': 'Enquiry not found'}, status=404)

        except tbl_category.DoesNotExist:
            return JsonResponse({'error': 'Category not found'}, status=404)

        except tbl_college.DoesNotExist:
            return JsonResponse({'error': 'College not found'}, status=404)

        except tbl_program.DoesNotExist:
            return JsonResponse({'error': 'Programme not found'}, status=404)

        except tbl_specialization.DoesNotExist:
            return JsonResponse({'error': 'Specialization not found'}, status=404)

    return JsonResponse(
        {'error': 'Method not allowed'},
        status=405
    )


@csrf_exempt
def delete_enquiry(request, enquiry_id):
    if request.method == 'DELETE':
        try:
            enquiry_record = tbl_enquiry.objects.get(id=enquiry_id)
            enquiry_record.delete()
            return JsonResponse({'message': 'Enquiry deleted successfully'}, status=200)

        except tbl_enquiry.DoesNotExist:
            return JsonResponse({'error': 'Enquiry not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)



@csrf_exempt
def enquiryfollowup(request, enquiry_id):
    if request.method == 'POST':
        enquiry_id = tbl_enquiry.objects.get(id=enquiry_id)
        enquiryfollowup_date = request.POST.get('enquiryFollowupDate')
        enquiryfollowup_nextdate = request.POST.get('enquiryFollowupNextDate')
        enquiryfollowup_details = request.POST.get('enquiryFollowupDetails')
        enquiry_followup_exists = tbl_enquiryfollowup.objects.filter(
            enquiry=enquiry_id,
            enquiryfollowup_date=enquiryfollowup_date,
            enquiryfollowup_details=enquiryfollowup_details
        ).exists()

        if enquiry_followup_exists:
            return JsonResponse(
                {'error': 'Enquiry follow-up already exists'},
                status=400
            )

        tbl_enquiryfollowup.objects.create(
            enquiry=enquiry_id,
            enquiryfollowup_date=enquiryfollowup_date,
            enquiryfollowup_details=enquiryfollowup_details,
            enquiryfollowup_nextdate=enquiryfollowup_nextdate
        )

        return JsonResponse(
            {'message': 'Enquiry follow-up added successfully'},
            status=201
        )
    if request.method == 'GET':
        enquiry_followup_data = list(
            tbl_enquiryfollowup.objects
            .values(
                'id',
                'enquiry',
                'enquiryfollowup_date',
                'enquiryfollowup_details',
                'enquiryfollowup_nextdate'
            )
            .order_by('-id')
        )

        return JsonResponse(
            {'enquiryFollowupData': enquiry_followup_data}
        )

    return JsonResponse(
        {'error': 'Method not allowed'},
        status=405
    )


@csrf_exempt
def update_enquiryfollowup(request, enquiryfollowup_id):
    if request.method == 'POST':
        try:
            enquiry_followup_record = tbl_enquiryfollowup.objects.get(id=enquiryfollowup_id)

            enquiry_followup_record.enquiry = tbl_enquiry.objects.get(id=request.POST.get('enquiryId'))
            enquiry_followup_record.enquiryfollowup_date = request.POST.get('enquiryFollowupDate')
            enquiry_followup_record.enquiryfollowup_details = request.POST.get('enquiryFollowupDetails')
            enquiry_followup_record.enquiryfollowup_status = request.POST.get('enquiryFollowupStatus')

            enquiry_followup_record.save()

            return JsonResponse({'message': 'Enquiry follow-up updated successfully'}, status=200)

        except tbl_enquiryfollowup.DoesNotExist:
            return JsonResponse({'error': 'Enquiry follow-up not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def delete_enquiryfollowup(request, enquiryfollowup_id):
    if request.method == 'DELETE':
        try:
            enquiry_followup_record = tbl_enquiryfollowup.objects.get(id=enquiryfollowup_id)
            enquiry_followup_record.delete()
            return JsonResponse({'message': 'Enquiry follow-up deleted successfully'}, status=200)

        except tbl_enquiryfollowup.DoesNotExist:
            return JsonResponse({'error': 'Enquiry follow-up not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt

def dailylog(request):
    if request.method == 'POST':
        dailylog_date = request.POST.get('dailylogDate')
        dailylog_intime = request.POST.get('dailylogIntime')
        dailylog_outtime = request.POST.get('dailylogOuttime')
        dailylog_remark = request.POST.get('dailylogRemark')
        dailylog_progress = request.POST.get('dailylogProgress')
        admission_id = tbl_admission.objects.get(id=request.POST.get('admissionId'))
        batch_id = tbl_batch.objects.get(id=request.POST.get('batchId'))

        # Create a new daily log record
        dailylog_record = tbl_dailylog.objects.create(
            dailylog_date=dailylog_date,
            dailylog_intime=dailylog_intime,
            dailylog_outtime=dailylog_outtime,
            dailylog_remark=dailylog_remark,
            dailylog_progress=dailylog_progress,
            admission=admission_id,
            batch=batch_id,
        )
        return JsonResponse({'msg': 'Daily log created successfully'}, status=201)

    if request.method == 'GET':
        dailylogs_data = list(
            tbl_dailylog.objects
            .values('id', 'dailylog_date', 'dailylog_intime', 'dailylog_outtime', 'dailylog_remark', 'dailylog_progress', 'admission_id', 'batch_id')
            .order_by('dailylog_date')
        )
        return JsonResponse({'dailylogsData': dailylogs_data})

    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt


def delete_dailylog(request, dailylog_id):
    if request.method == 'DELETE':
        try:
            dailylog_record = tbl_dailylog.objects.get(id=dailylog_id)
            dailylog_record.delete()
            return JsonResponse({'msg': 'Daily log deleted successfully'}, status=200)
        except tbl_dailylog.DoesNotExist:
            return JsonResponse({'error': 'Daily log not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt

def update_dailylog(request, dailylog_id):
    if request.method == 'POST':
        try:
            dailylog_record = tbl_dailylog.objects.get(id=dailylog_id)
            dailylog_date = request.POST.get('dailylogDate')
            dailylog_intime = request.POST.get('dailylogIntime')
            dailylog_outtime = request.POST.get('dailylogOuttime')
            dailylog_remark = request.POST.get('dailylogRemark')
            dailylog_progress = request.POST.get('dailylogProgress')
            admission_id = tbl_admission.objects.get(id=request.POST.get('admissionId'))
            batch_id = tbl_batch.objects.get(id=request.POST.get('batchId'))

            # Update the daily log record
            dailylog_record.dailylog_date = dailylog_date
            dailylog_record.dailylog_intime = dailylog_intime
            dailylog_record.dailylog_outtime = dailylog_outtime
            dailylog_record.dailylog_remark = dailylog_remark
            dailylog_record.dailylog_progress = dailylog_progress
            dailylog_record.admission_id = admission_id
            dailylog_record.batch_id = batch_id
            dailylog_record.save()

            return JsonResponse({'msg': 'Daily log updated successfully'}, status=200)
        except tbl_dailylog.DoesNotExist:
            return JsonResponse({'error': 'Daily log not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)



# ADMISSION


def create_admission_member(request, index, batch, category=None):

    def get_value(field):
        value = request.POST.get(f'{field}_{index}')

        if value is None and index == 0:
            value = request.POST.get(field)

        return value

    def get_file(field):
        file = request.FILES.get(f'{field}_{index}')

        if file is None and index == 0:
            file = request.FILES.get(field)

        return file

    # Read form data
    admission_regno = get_value('admissionNumber')
    enquiry_id = get_value('selectEnquiry')
    admission_name = get_value('admissionName')
    admission_photo = get_file('admissionPhoto')
    admission_dob = get_value('admissionDOB')
    admission_gender = get_value('admissionGender')
    admission_parentname = get_value('admissionParentName')
    admission_mobile = get_value('admissionMobile')
    admission_alternatemobile = get_value('admissionAlternateMobile')
    admission_address = get_value('admissionAddress')
    admission_pincode = get_value('admissionPincode')
    admission_date = get_value('admissionDate')
    admission_educationtype = get_value('admissionEducationType')

    # Check duplicate registration number
    if tbl_admission.objects.filter(
        admission_regno=admission_regno
    ).exists():
        raise ValueError(
            f"Admission number {admission_regno} already exists"
        )

    # Get enquiry
    if enquiry_id:
        enquiry = tbl_enquiry.objects.get(id=enquiry_id)
    else:
        enquiry = None

    # Default education details
    college = None
    program = None
    specialization = None
    schoolname = None
    schoolclass = None
    qualification = None

    # College
    if admission_educationtype == 'College':

        college = tbl_college.objects.get(
            id=get_value('selectCollege')
        )

        program = tbl_program.objects.get(
            id=get_value('selectProgram')
        )

        specialization = tbl_specialization.objects.get(
            id=get_value('selectSpecialization')
        )

    # School
    elif admission_educationtype == 'School':

        schoolname = get_value('admissionSchoolName')
        schoolclass = get_value('admissionSchoolClass')

    # Other
    elif admission_educationtype == 'Other':

        qualification = get_value('admissionQualification')

    else:
        raise ValueError('Invalid education type')

    # Create admission
    admission_record = tbl_admission.objects.create(
        admission_regno=admission_regno,
        enquiry=enquiry,
        batch=batch,
        admission_studentname=admission_name,
        admission_photo=admission_photo,
        admission_dob=admission_dob,
        admission_gender=admission_gender,
        admission_parentname=admission_parentname,
        admission_mobile=admission_mobile,
        admission_alternatemobile=admission_alternatemobile,
        admission_address=admission_address,
        admission_pincode=admission_pincode,
        admission_date=admission_date,
        admission_educationtype=admission_educationtype,
        college=college,
        program=program,
        specialization=specialization,
        admission_schoolname=schoolname,
        admission_schoolclass=schoolclass,
        admission_qualification=qualification
    )

    return admission_record


@csrf_exempt
def admission(request):

    if request.method == 'POST':

        try:
            batch_type = request.POST.get('batchType')

            # Individual admission
            if batch_type == 'Individual':
                member_count = 1

            # Group admission
            elif batch_type == 'Group':

                try:
                    member_count = int(request.POST.get('memberCount', 0))
                except (ValueError, TypeError):
                    return JsonResponse({
                        'error': 'Invalid member count'
                    }, status=400)

                if member_count < 2:
                    return JsonResponse({
                        'error': 'A group must have at least 2 members'
                    }, status=400)

            else:
                return JsonResponse({
                    'error': 'Invalid batch type'
                }, status=400)

            # Get common batch details
            category = tbl_category.objects.get(
                id=request.POST.get('selectCategory')
            )

            technology = tbl_technology.objects.get(
                id=request.POST.get('selectTechnology')
            )

            with transaction.atomic():

                # Create one batch
                batch = tbl_batch.objects.create(
                    batch_code='BAT-' + uuid.uuid4().hex[:8].upper(),
                    batch_type=batch_type,
                    batch_status='Active',
                    category=category,
                    technology=technology
                )

                created_admissions = []

                # Create all members under the same batch
                for i in range(member_count):

                    admission_record = create_admission_member(
                        request,
                        i,
                        batch
                    )

                    created_admissions.append(admission_record.id)

            return JsonResponse({
                'msg': 'Admission created successfully',
                'batchId': batch.id,
                'batchCode': batch.batch_code,
                'batchType': batch.batch_type,
                'admissionIds': created_admissions
            }, status=201)

        except ValueError as e:
            return JsonResponse({'error': str(e)}, status=400)

        except tbl_category.DoesNotExist:
            return JsonResponse({'error': 'Category not found'}, status=404)

        except tbl_technology.DoesNotExist:
            return JsonResponse({'error': 'Technology not found'}, status=404)

        except tbl_enquiry.DoesNotExist:
            return JsonResponse({'error': 'Enquiry not found'}, status=404)

        except tbl_college.DoesNotExist:
            return JsonResponse({'error': 'College not found'}, status=404)

        except tbl_program.DoesNotExist:
            return JsonResponse({'error': 'Programme not found'}, status=404)

        except tbl_specialization.DoesNotExist:
            return JsonResponse({'error': 'Specialization not found'}, status=404)

    if request.method == 'GET':

        admission_data = list(
            tbl_admission.objects
            .values(
                'id',
                'admission_regno',
                'enquiry_id',
                'batch_id',
                'batch__batch_code',
                'batch__batch_type',
                'batch__category__category_name',
                'batch__technology__technology_name',
                'admission_studentname',
                'admission_photo',
                'admission_dob',
                'admission_gender',
                'admission_parentname',
                'admission_mobile',
                'admission_alternatemobile',
                'admission_address',
                'admission_pincode',
                'admission_date',
                'admission_educationtype',
                'college_id',
                'program_id',
                'program__program_name',
                'specialization_id',
                'specialization__specialization_name',
                'admission_schoolname',
                'admission_schoolclass',
                'admission_qualification',
            )
            .order_by('-id')
        )

        return JsonResponse({
            'AdmissionData': admission_data
        })

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)


@csrf_exempt
def delete_admission(request, admission_id):

    if request.method == 'DELETE':
        try:
            with transaction.atomic():

                admission_record = tbl_admission.objects.get(
                    id=admission_id
                )

                # Get the batch before deleting admission.
                batch = admission_record.batch

                # Delete only the selected admission.
                admission_record.delete()

                # Check whether other students are using this batch.
                remaining_members = tbl_admission.objects.filter(
                    batch=batch
                ).exists()

                # Delete batch only if no admissions remain.
                if not remaining_members:
                    batch.delete()

            return JsonResponse({
                'msg': 'Admission deleted successfully'
            }, status=200)

        except tbl_admission.DoesNotExist:
            return JsonResponse({
                'error': 'Admission not found'
            }, status=404)

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)

# UPDATE ADMISSION

@csrf_exempt
def update_admission(request, admission_id):

    if request.method == 'POST':

        try:
            admission_record = tbl_admission.objects.get(id=admission_id)

            # Read form data
            admission_regno = request.POST.get('admissionNumber')
            enquiry_id = request.POST.get('selectEnquiry')
            admission_name = request.POST.get('admissionName')
            admission_dob = request.POST.get('admissionDOB')
            admission_gender = request.POST.get('admissionGender')
            admission_parentname = request.POST.get('admissionParentName')
            admission_mobile = request.POST.get('admissionMobile')
            admission_alternatemobile = request.POST.get('admissionAlternateMobile')
            admission_address = request.POST.get('admissionAddress')
            admission_pincode = request.POST.get('admissionPincode')
            admission_date = request.POST.get('admissionDate')
            admission_educationtype = request.POST.get('admissionEducationType')

            # Check duplicate admission number
            admission_record_exists = tbl_admission.objects.filter(
                admission_regno=admission_regno
            ).exclude(id=admission_id).exists()

            if admission_record_exists:
                return JsonResponse({
                    'error': 'Admission number already exists'
                }, status=400)

            # Get enquiry
            if enquiry_id:
                enquiry = tbl_enquiry.objects.get(id=enquiry_id)
            else:
                enquiry = None

            # Default education details
            college = None
            program = None
            specialization = None
            admission_schoolname = None
            admission_schoolclass = None
            admission_qualification = None

            # College
            if admission_educationtype == 'College':

                college = tbl_college.objects.get(
                    id=request.POST.get('selectCollege')
                )

                program = tbl_program.objects.get(
                    id=request.POST.get('selectProgram')
                )

                specialization = tbl_specialization.objects.get(
                    id=request.POST.get('selectSpecialization')
                )

            # School
            elif admission_educationtype == 'School':

                admission_schoolname = request.POST.get('admissionSchoolName')
                admission_schoolclass = request.POST.get('admissionSchoolClass')

            # Other
            elif admission_educationtype == 'Other':

                admission_qualification = request.POST.get('admissionQualification')

            else:
                return JsonResponse({
                    'error': 'Invalid education type'
                }, status=400)

            # Update admission details
            admission_record.admission_regno = admission_regno
            admission_record.enquiry = enquiry
            admission_record.admission_studentname = admission_name

            # Update photo only if a new photo is uploaded
            if request.FILES.get('admissionPhoto'):
                admission_record.admission_photo = request.FILES.get(
                    'admissionPhoto'
                )

            admission_record.admission_dob = admission_dob
            admission_record.admission_gender = admission_gender
            admission_record.admission_parentname = admission_parentname
            admission_record.admission_mobile = admission_mobile
            admission_record.admission_alternatemobile = admission_alternatemobile
            admission_record.admission_address = admission_address
            admission_record.admission_pincode = admission_pincode
            admission_record.admission_date = admission_date
            admission_record.admission_educationtype = admission_educationtype

            admission_record.college = college
            admission_record.program = program
            admission_record.specialization = specialization

            admission_record.admission_schoolname = admission_schoolname
            admission_record.admission_schoolclass = admission_schoolclass
            admission_record.admission_qualification = admission_qualification

            # Keep existing batch
            admission_record.save()

            return JsonResponse({
                'msg': 'Admission updated successfully',
                'admissionId': admission_record.id,
                'batchId': admission_record.batch_id
            }, status=200)

        except tbl_admission.DoesNotExist:
            return JsonResponse({
                'error': 'Admission not found'
            }, status=404)

        except tbl_enquiry.DoesNotExist:
            return JsonResponse({
                'error': 'Enquiry not found'
            }, status=404)

        except tbl_college.DoesNotExist:
            return JsonResponse({
                'error': 'College not found'
            }, status=404)

        except tbl_program.DoesNotExist:
            return JsonResponse({
                'error': 'Programme not found'
            }, status=404)

        except tbl_specialization.DoesNotExist:
            return JsonResponse({
                'error': 'Specialization not found'
            }, status=404)

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)


def batches(request):

    if request.method == 'GET':

        batch_id = request.GET.get('batchId')

        # View one batch's details
        if batch_id:

            try:
                batch = tbl_batch.objects.select_related(
                    'category',
                    'technology'
                ).get(id=batch_id)

                members = batch.tbl_admission_set.all()

                members_data = []

                for member in members:
                    members_data.append({
                        'admission_id': member.id,
                        'admission_number': member.admission_regno,
                        'student_name': member.admission_studentname,
                        'student_mobile': member.admission_mobile
                    })

                return JsonResponse({
                    'BatchId': batch.batch_code,
                    'Category': batch.category.category_name,
                    'BatchType': batch.batch_type,
                    'Technology': batch.technology.technology_name,
                    'Status': batch.batch_status,
                    'MemberCount': len(members_data),
                    'BatchMembers': members_data
                })

            except tbl_batch.DoesNotExist:
                return JsonResponse(
                    {'error': 'Batch not found'},
                    status=404
                )

        # Get all batches
        batches = tbl_batch.objects.select_related(
            'category',
            'technology'
        ).prefetch_related(
            'tbl_admission_set'
        ).order_by('-id')

        batches_data = []

        for batch in batches:

            members = batch.tbl_admission_set.all()

            students = [
                member.admission_studentname
                for member in members
            ]

            batches_data.append({
                'id': batch.id,
                'batch_code': batch.batch_code,
                'batch_type': batch.batch_type,
                'batch_status': batch.batch_status,
                'category': batch.category.category_name,
                'technology': batch.technology.technology_name,
                'member_count': len(students),
                'students': students
            })

        return JsonResponse({
            'BatchesData': batches_data
        })

    return JsonResponse(
        {'error': 'Method not allowed'},
        status=405
    )



@csrf_exempt
def assign_faculty(request, bat_id):

    if request.method == 'POST':

        try:
            batch = tbl_batch.objects.get(id=bat_id)

            faculty_id = request.POST.get('facultyId')

            if not faculty_id:
                return JsonResponse(
                    {'error': 'Faculty ID is required'}, status=400
                )

            user = tbl_user.objects.get(id=faculty_id)

            duplicate = tbl_facultyassignment.objects.filter(
                batch=batch,
                user=user
            ).exists()

            if duplicate:
                return JsonResponse(
                    {'error': 'Faculty already assigned'}, status=400
                )

            assignment = tbl_facultyassignment.objects.create(
                batch=batch,
                user=user
            )

            return JsonResponse({
                'msg': 'Faculty assigned successfully',
                'assignmentId': assignment.id
            }, status=201)

        except tbl_batch.DoesNotExist:
            return JsonResponse(
                {'error': 'Batch not found'}, status=404
            )

        except tbl_user.DoesNotExist:
            return JsonResponse(
                {'error': 'Faculty not found'}, status=404
            )

    elif request.method == 'GET':

        try:
            batch = tbl_batch.objects.get(id=bat_id)

            assignments = tbl_facultyassignment.objects.filter(
                batch=batch
            )

            assignment_data = []

            for assignment in assignments:

                assignment_data.append({
                    'assignmentId': assignment.id,
                    'batchId': batch.id,
                    'batchCode': batch.batch_code,
                    'batchType': batch.batch_type,
                    'facultyId': assignment.user.id,
                    'facultyName': assignment.user.user_name
                })

            return JsonResponse({
                'BatchId': batch.batch_code,
                'BatchType': batch.batch_type,
                'AssignmentData': assignment_data
            })

        except tbl_batch.DoesNotExist:
            return JsonResponse(
                {'error': 'Batch not found'}, status=404
            )

    return JsonResponse(
        {'error': 'Method not allowed'}, status=405
    )


@csrf_exempt
def update_assign_faculty(request, assignment_id):

    if request.method == 'POST':

        try:
            assignment = tbl_facultyassignment.objects.get(
                id=assignment_id
            )

            faculty_id = request.POST.get('facultyId')

            if not faculty_id:
                return JsonResponse(
                    {'error': 'Faculty ID is required'}, status=400
                )

            user = tbl_user.objects.get(id=faculty_id)

            duplicate = tbl_facultyassignment.objects.filter(
                batch=assignment.batch,
                user=user
            ).exclude(id=assignment.id).exists()

            if duplicate:
                return JsonResponse(
                    {'error': 'Faculty already assigned'}, status=400
                )

            assignment.user = user
            assignment.save()

            return JsonResponse({
                'msg': 'Faculty assignment updated successfully'
            })

        except tbl_facultyassignment.DoesNotExist:
            return JsonResponse(
                {'error': 'Assignment not found'}, status=404
            )

        except tbl_user.DoesNotExist:
            return JsonResponse(
                {'error': 'Faculty not found'}, status=404
            )

    return JsonResponse(
        {'error': 'Method not allowed'}, status=405
    )


@csrf_exempt
def delete_assign_faculty(request, assignment_id):

    if request.method == 'DELETE':

        try:
            assignment = tbl_facultyassignment.objects.get(
                id=assignment_id
            )

            assignment.delete()

            return JsonResponse({
                'msg': 'Faculty assignment deleted successfully'
            })

        except tbl_facultyassignment.DoesNotExist:
            return JsonResponse(
                {'error': 'Assignment not found'}, status=404
            )

    return JsonResponse(
        {'error': 'Method not allowed'}, status=405
    )




@csrf_exempt
def project_discussion(request, bat_id):

    if request.method == 'POST':

        try:
            batch = tbl_batch.objects.get(id=bat_id)

            project_title = request.POST.get('projectTitle')
            project_description = request.POST.get('projectDescription')
            project_abstract = request.FILES.get('projectAbstract')
            project_usecasediagram = request.FILES.get('projectUseCaseDiagram')

            if not project_title:
                return JsonResponse(
                    {'error': 'Project title is required'},
                    status=400
                )

            tbl_project.objects.create(
                batch=batch,
                project_title=project_title,
                project_description=project_description,
                project_abstract=project_abstract,
                project_usecasediagram=project_usecasediagram
            )

            return JsonResponse({
                'msg': 'Project discussion added successfully'
            }, status=201)

        except tbl_batch.DoesNotExist:
            return JsonResponse(
                {'error': 'Batch not found'}, status=404
            )

    elif request.method == 'GET':

        try:
            batch = tbl_batch.objects.get(id=bat_id)

            projects = tbl_project.objects.filter(
                batch=batch
            ).order_by('-id')

            project_data = []

            for project in projects:

                project_data.append({
                    'projectId': project.id,
                    'batchId': batch.id,
                    'batchCode': batch.batch_code,
                    'batchType': batch.batch_type,
                    'projectTitle': project.project_title,
                    'projectDescription': project.project_description,
                    'projectAbstract': project.project_abstract.url if project.project_abstract else None,
                    'projectUseCaseDiagram': project.project_usecasediagram.url if project.project_usecasediagram else None,
                    'projectStatus': project.project_status
                })

            return JsonResponse({
                'BatchId': batch.batch_code,
                'BatchType': batch.batch_type,
                'ProjectData': project_data
            })

        except tbl_batch.DoesNotExist:
            return JsonResponse(
                {'error': 'Batch not found'}, status=404
            )

    return JsonResponse(
        {'error': 'Method not allowed'}, status=405
    )

def accept_project_discussion(request, project_id):

    if request.method == 'POST':

        try:
            project = tbl_project.objects.get(id=project_id)
            project.project_status = 'Accepted'
            project.save()

            return JsonResponse({
                'msg': 'Project discussion accepted successfully'
            })

        except tbl_project.DoesNotExist:
            return JsonResponse({
                'error': 'Project not found'
            }, status=404)

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)


def reject_project_discussion(request, project_id):

    if request.method == 'POST':

        try:
            project = tbl_project.objects.get(id=project_id)
            project.project_status = 'Rejected'
            project.save()

            return JsonResponse({
                'msg': 'Project discussion rejected successfully'
            })

        except tbl_project.DoesNotExist:
            return JsonResponse({
                'error': 'Project not found'
            }, status=404)

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)



@csrf_exempt
def project_document(request, project_id):

    if request.method == 'POST':
        try:
            project = tbl_project.objects.get(id=project_id)

            document_name = request.POST.get('documentName')
            document_file = request.FILES.get('documentFile')

            if not document_name or not document_file:
                return JsonResponse({
                    'error': 'Document name and file are required'
                }, status=400)

            document = tbl_projectdocument.objects.create(
                project=project,
                projectdocument_name=document_name,
                projectdocument_path=document_file
            )

            return JsonResponse({
                'msg': 'Document added successfully',
                'documentId': document.id
            }, status=201)

        except tbl_project.DoesNotExist:
            return JsonResponse({
                'error': 'Project not found'
            }, status=404)

    elif request.method == 'GET':
        try:
            project = tbl_project.objects.get(id=project_id)

            documents = tbl_projectdocument.objects.filter(
                project=project
            )

            document_data = []

            for document in documents:
                document_data.append({
                    'documentId': document.id,
                    'projectId': project.id,
                    'documentName': document.projectdocument_name,
                    'documentPath': document.projectdocument_path.url
                })

            return JsonResponse({
                'projectId': project.id,
                'projectTitle': project.project_title,
                'DocumentData': document_data
            })

        except tbl_project.DoesNotExist:
            return JsonResponse({
                'error': 'Project not found'
            }, status=404)

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)



@csrf_exempt
def backlog(request, project_id):
    if request.method == 'POST':
        try:
            project = tbl_project.objects.get(id=project_id)

            backlog_title = request.POST.get('backlogTitle')
            backlog_description = request.POST.get('backlogDescription')
            backlog_estimatedhours = request.POST.get('backlogEstimatedHours')

            if not backlog_title:
                return JsonResponse({
                    'error': 'Backlog title is required'
                }, status=400)

            backlog = tbl_backlog.objects.create(
                project=project,
                backlog_title=backlog_title,
                backlog_description=backlog_description,
                backlog_estimatedhours=backlog_estimatedhours
            )

            return JsonResponse({
                'msg': 'Backlog added successfully',
                'backlogId': backlog.id
            }, status=201)

        except tbl_project.DoesNotExist:
            return JsonResponse({
                'error': 'Project not found'
            }, status=404)

    if request.method == 'GET':
        try:
            project = tbl_project.objects.get(id=project_id)

            backlogs = tbl_backlog.objects.filter(
                project=project
            ).order_by('-id')

            backlog_data = []

            for backlog in backlogs:
                backlog_data.append({
                    'backlogId': backlog.id,
                    'projectId': project.id,
                    'backlogTitle': backlog.backlog_title,
                    'backlogDescription': backlog.backlog_description,
                    'backlogStatus': backlog.backlog_status,
                    'backlogEstimatedHours': backlog.backlog_estimatedhours
                })

            return JsonResponse({
                'projectId': project.id,
                'projectTitle': project.project_title,
                'BacklogData': backlog_data
            })

        except tbl_project.DoesNotExist:
            return JsonResponse({
                'error': 'Project not found'
            }, status=404)

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)

@csrf_exempt
def update_backlog(request, backlog_id):
    if request.method == 'POST':
        try:
            backlog_record = tbl_backlog.objects.get(id=backlog_id)

            backlog_record.backlog_title = request.POST.get('backlogTitle')
            backlog_record.backlog_description = request.POST.get('backlogDescription')
            backlog_record.backlog_estimatedhours = request.POST.get('backlogEstimatedHours')

            backlog_record.save()

            return JsonResponse({'message': 'Backlog updated successfully'}, status=200)

        except tbl_backlog.DoesNotExist:
            return JsonResponse({'error': 'Backlog not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def delete_backlog(request, backlog_id):
    if request.method == 'DELETE':
        try:
            backlog_record = tbl_backlog.objects.get(id=backlog_id)
            backlog_record.delete()
            return JsonResponse({'message': 'Backlog deleted successfully'}, status=200)

        except tbl_backlog.DoesNotExist:
            return JsonResponse({'error': 'Backlog not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)




@csrf_exempt
def sprint(request, project_id):

    if request.method == 'POST':
        try:
            project = tbl_project.objects.get(id=project_id)

            sprint_name = request.POST.get('sprintName')
            sprint_date = request.POST.get('sprintDate')
            backlog_ids = request.POST.getlist('backlogIds')

            if not sprint_name or not sprint_date:
                return JsonResponse({
                    'error': 'Sprint name and date are required'
                }, status=400)

            if not backlog_ids:
                return JsonResponse({
                    'error': 'Please select at least one backlog'
                }, status=400)

            with transaction.atomic():

                sprint_record = tbl_sprint.objects.create(
                    project=project,
                    sprint_name=sprint_name,
                    sprint_date=sprint_date
                )

                for backlog_id in backlog_ids:

                    backlog_record = tbl_backlog.objects.get(
                        id=backlog_id
                    )

                    tbl_sprintbacklog.objects.create(
                        sprint=sprint_record,
                        backlog=backlog_record
                    )

            return JsonResponse({
                'msg': 'Sprint added successfully',
                'sprintId': sprint_record.id
            }, status=201)

        except tbl_project.DoesNotExist:
            return JsonResponse({
                'error': 'Project not found'
            }, status=404)

        except tbl_backlog.DoesNotExist:
            return JsonResponse({
                'error': 'Backlog not found'
            }, status=404)

    elif request.method == 'GET':
        try:
            project = tbl_project.objects.get(id=project_id)

            sprints = tbl_sprint.objects.filter(
                project=project
            ).order_by('-id')

            sprint_data = []

            for sprint_record in sprints:

                sprint_backlogs = tbl_sprintbacklog.objects.filter(
                    sprint=sprint_record
                )

                backlog_data = []

                for item in sprint_backlogs:
                    backlog_data.append({
                        'backlogId': item.backlog.id,
                        'backlogTitle': item.backlog.backlog_title
                    })

                sprint_data.append({
                    'sprintId': sprint_record.id,
                    'sprintName': sprint_record.sprint_name,
                    'sprintDate': sprint_record.sprint_date,
                    'sprintStatus': sprint_record.sprint_status,
                    'sprintRemark': sprint_record.sprint_remark,
                    'BacklogData': backlog_data
                })

            return JsonResponse({
                'projectId': project.id,
                'projectTitle': project.project_title,
                'SprintData': sprint_data
            })

        except tbl_project.DoesNotExist:
            return JsonResponse({
                'error': 'Project not found'
            }, status=404)

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)

@csrf_exempt
def sprintdelete(request, sprint_id):

    if request.method == 'DELETE':

        try:
            sprint_record = tbl_sprint.objects.get(id=sprint_id)
            sprint_record.delete()

            return JsonResponse({
                'msg': 'Sprint deleted successfully'
            })

        except tbl_sprint.DoesNotExist:
            return JsonResponse({
                'error': 'Sprint not found'
            }, status=404)

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)

def sprintcomplete(request, sprint_id):

    if request.method == 'POST':

        try:
            sprint_record = tbl_sprint.objects.get(id=sprint_id)
            sprint_record.sprint_status = 'Completed'
            sprint_record.save()

            return JsonResponse({
                'msg': 'Sprint marked as completed successfully'
            })

        except tbl_sprint.DoesNotExist:
            return JsonResponse({
                'error': 'Sprint not found'
            }, status=404)

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)


@csrf_exempt
def sprintremark(request, sprint_id):

    if request.method == 'POST':

        try:
            sprint_record = tbl_sprint.objects.get(id=sprint_id)

            remark = request.POST.get('sprintRemark')

            if not remark:
                return JsonResponse({
                    'error': 'Sprint remark is required'
                }, status=400)

            sprint_record.sprint_remark = remark
            sprint_record.save()

            return JsonResponse({
                'msg': 'Sprint remark added successfully'
            })

        except tbl_sprint.DoesNotExist:
            return JsonResponse({
                'error': 'Sprint not found'
            }, status=404)

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)



@csrf_exempt
def dailytask(request, project_id):

    if request.method == 'POST':
        try:
            project = tbl_project.objects.get(id=project_id)

            dailytask_date = request.POST.get('dailytaskDate')
            dailytask_hours = request.POST.get('dailytaskHours')
            dailytask_description = request.POST.get('dailytaskDescription')
            backlog_id = request.POST.get('backlogId')

            if not dailytask_date or not dailytask_hours or not backlog_id:
                return JsonResponse({
                    'error': 'Date, hours, and backlog are required'
                }, status=400)

            backlog_record = tbl_backlog.objects.get(id=backlog_id)

            dailytask_record = tbl_dailytask.objects.create(
                project=project,
                backlog=backlog_record,
                dailytask_date=dailytask_date,
                dailytask_estimatedhours=dailytask_hours,
                dailytask_description=dailytask_description
            )

            return JsonResponse({
                'msg': 'Daily task added successfully',
                'dailytaskId': dailytask_record.id
            }, status=201)

        except tbl_project.DoesNotExist:
            return JsonResponse({
                'error': 'Project not found'
            }, status=404)

        except tbl_backlog.DoesNotExist:
            return JsonResponse({
                'error': 'Backlog not found'
            }, status=404)

    elif request.method == 'GET':
        try:
            project = tbl_project.objects.get(id=project_id)

            daily_tasks = tbl_dailytask.objects.filter(
                project=project
            ).order_by('-id')

            daily_task_data = []

            for task in daily_tasks:
                daily_task_data.append({
                    'dailytaskId': task.id,
                    'projectId': project.id,
                    'backlogId': task.backlog.id,
                    'backlogTitle': task.backlog.backlog_title,
                    'dailytaskDate': task.dailytask_date,
                    'dailytaskHours': task.dailytask_estimatedhours,
                    'dailytaskDescription': task.dailytask_description,
                    'dailytaskStatus': task.dailytask_status,
                    'dailytaskRemark': task.dailytask_remark
                })

            return JsonResponse({
                'projectId': project.id,
                'projectTitle': project.project_title,
                'dailyTasks': daily_task_data
            })

        except tbl_project.DoesNotExist:
            return JsonResponse({
                'error': 'Project not found'
            }, status=404)

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)


@csrf_exempt
def dailytaskcomplete(request, dailytask_id):

    if request.method == 'POST':

        try:
            dailytask_record = tbl_dailytask.objects.get(id=dailytask_id)
            dailytask_record.dailytask_status = 'Completed'
            dailytask_record.save()

            return JsonResponse({
                'msg': 'Daily task marked as completed successfully'
            })

        except tbl_dailytask.DoesNotExist:
            return JsonResponse({
                'error': 'Daily task not found'
            }, status=404)

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)

@csrf_exempt
def dailytaskremark(request, dailytask_id):

    if request.method == 'POST':

        try:
            dailytask_record = tbl_dailytask.objects.get(id=dailytask_id)

            remark = request.POST.get('dailytaskRemark')

            if not remark:
                return JsonResponse({
                    'error': 'Daily task remark is required'
                }, status=400)

            dailytask_record.dailytask_remark = remark
            dailytask_record.save()

            return JsonResponse({
                'msg': 'Daily task remark added successfully'
            })

        except tbl_dailytask.DoesNotExist:
            return JsonResponse({
                'error': 'Daily task not found'
            }, status=404)

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)

@csrf_exempt
def roles(request):
    if request.method == 'POST':
        role_name = request.POST.get('roleName', '').strip()

        if not role_name:
            return JsonResponse({'error': 'Role name is required'}, status=400)

        if tbl_role.objects.filter(role_name__iexact=role_name).exists():
            return JsonResponse({'error': 'Role name already exists'}, status=400)

        tbl_role.objects.create(role_name=role_name)

        return JsonResponse({'msg': 'Role created successfully'}, status=201)

    if request.method == 'GET':
        roles_data = list(
            tbl_role.objects
            .values('id', 'role_name')
            .order_by('role_name')
        )
        return JsonResponse({'rolesData': roles_data})

    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def update_role(request, role_id):
    if request.method == 'POST':
        try:
            role_record = tbl_role.objects.get(id=role_id)
            role_name = request.POST.get('roleName', '').strip()

            if not role_name:
                return JsonResponse({'error': 'Role name is required'}, status=400)

            if tbl_role.objects.filter(
                role_name__iexact=role_name
            ).exclude(id=role_id).exists():
                return JsonResponse({'error': 'Role name already exists'}, status=400)

            role_record.role_name = role_name
            role_record.save()

            return JsonResponse({'msg': 'Role updated successfully'}, status=200)

        except tbl_role.DoesNotExist:
            return JsonResponse({'error': 'Role not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def delete_role(request, role_id):
    if request.method == 'DELETE':
        try:
            role_record = tbl_role.objects.get(id=role_id)
            role_record.delete()

            return JsonResponse({'msg': 'Role deleted successfully'}, status=200)

        except tbl_role.DoesNotExist:
            return JsonResponse({'error': 'Role not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def screens(request):
    if request.method == 'POST':
        screen_code = request.POST.get('screenCode', '').strip().upper()
        screen_name = request.POST.get('screenName', '').strip()
        screen_module = request.POST.get('screenModule', '').strip()

        if not screen_code or not screen_name or not screen_module:
            return JsonResponse({'error': 'All fields are required'}, status=400)

        if tbl_screen.objects.filter(screen_code__iexact=screen_code).exists():
            return JsonResponse({'error': 'Screen code already exists'}, status=400)

        tbl_screen.objects.create(
            screen_code=screen_code,
            screen_name=screen_name,
            screen_module=screen_module
        )

        return JsonResponse({'msg': 'Screen registered successfully'}, status=201)

    if request.method == 'GET':
        screens_data = list(
            tbl_screen.objects
            .values('id', 'screen_code', 'screen_name', 'screen_module')
            .order_by('screen_module', 'screen_name')
        )

        return JsonResponse({'screensData': screens_data})

    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def role_screens(request, role_id):
    if request.method == 'GET':
        try:
            role = tbl_role.objects.get(id=role_id)

        except tbl_role.DoesNotExist:
            return JsonResponse({'error': 'Role not found'}, status=404)

        screens_data = list(
            tbl_rolescreen.objects
            .filter(role=role)
            .values(
                'screen__id',
                'screen__screen_code',
                'screen__screen_name',
                'screen__screen_module'
            )
            .order_by('screen__screen_module', 'screen__screen_name')
        )

        return JsonResponse({
            'roleId': role.id,
            'roleName': role.role_name,
            'screensData': screens_data
        })

    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def save_user_role_mapping(request):
    if request.method == 'POST':

        user_id = request.POST.get('userId')
        role_ids = request.POST.getlist('roleIds')
        screen_ids = request.POST.getlist('screenIds')

        # Validate required fields
        if not user_id or not role_ids:
            return JsonResponse({
                'error': 'User and roles are required'
            }, status=400)

        # Validate IDs
        try:
            user_id = int(user_id)

            role_ids = list(dict.fromkeys(
                int(role_id) for role_id in role_ids
            ))

            screen_ids = list(dict.fromkeys(
                int(screen_id) for screen_id in screen_ids
            ))

        except ValueError:
            return JsonResponse({
                'error': 'Invalid user, role or screen ID'
            }, status=400)

        # Get user
        try:
            user = tbl_user.objects.get(id=user_id)

        except tbl_user.DoesNotExist:
            return JsonResponse({
                'error': 'User not found'
            }, status=404)

        # Validate selected roles
        roles_data = tbl_role.objects.filter(id__in=role_ids)

        if roles_data.count() != len(role_ids):
            return JsonResponse({
                'error': 'Invalid role selected'
            }, status=400)

        # Validate selected screens
        screens_data = tbl_screen.objects.filter(id__in=screen_ids)

        if screens_data.count() != len(screen_ids):
            return JsonResponse({
                'error': 'Invalid screen selected'
            }, status=400)

        # Save mapping
        with transaction.atomic():

            tbl_userrole.objects.filter(user=user).delete()
            tbl_userscreen.objects.filter(user=user).delete()

            for role in roles_data:
                tbl_userrole.objects.create(
                    user=user,
                    role=role
                )

            for screen in screens_data:
                tbl_userscreen.objects.create(
                    user=user,
                    screen=screen
                )

        return JsonResponse({
            'msg': 'User role mapping saved successfully'
        }, status=201)

    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def user_role_mapping_list(request):
    if request.method == 'GET':

        users_data = []

        users = tbl_user.objects.filter(
            tbl_userrole__isnull=False
        ).distinct().order_by('user_name')

        for user in users:

            user_roles = tbl_userrole.objects.filter(
                user=user
            ).select_related('role')

            user_screens = tbl_userscreen.objects.filter(
                user=user
            ).select_related('screen')

            roles_data = [
                mapping.role.role_name
                for mapping in user_roles
            ]

            screens_data = [
                mapping.screen.screen_name
                for mapping in user_screens
            ]

            users_data.append({
                'userId': user.id,
                'userName': user.user_name,
                'roles': roles_data,
                'screens': screens_data
            })

        return JsonResponse({'usersData': users_data})

    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def edit_user_role_mapping(request, user_id):

    if request.method == 'GET':

        try:
            user = tbl_user.objects.get(id=user_id)

        except tbl_user.DoesNotExist:
            return JsonResponse({
                'error': 'User not found'
            }, status=404)

        role_ids = list(
            tbl_userrole.objects
            .filter(user=user)
            .values_list('role_id', flat=True)
        )

        screen_ids = list(
            tbl_userscreen.objects
            .filter(user=user)
            .values_list('screen_id', flat=True)
        )

        return JsonResponse({
            'userId': user.id,
            'userName': user.user_name,
            'roleIds': role_ids,
            'screenIds': screen_ids
        })

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)



@csrf_exempt
def delete_user_role_mapping(request, user_id):

    if request.method == 'DELETE':

        try:
            user = tbl_user.objects.get(id=user_id)

        except tbl_user.DoesNotExist:
            return JsonResponse({
                'error': 'User not found'
            }, status=404)

        with transaction.atomic():

            tbl_userrole.objects.filter(user=user).delete()

            tbl_userscreen.objects.filter(user=user).delete()

        return JsonResponse({
            'msg': 'User role mapping deleted successfully'
        }, status=200)

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)
