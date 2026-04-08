from rest_framework.decorators import api_view
from rest_framework.response import Response
import requests

@api_view(['GET'])
def student_summary(request, student_id):
    
    # Request-Response Pattern
    student = requests.get(f'http://127.0.0.1:8000/api/student/students/?student_id={student_id}').json()
    library = requests.get(f'http://127.0.0.1:8000/api/library/libraryrecords/?student_id={student_id}').json()
    payment = requests.get(f'http://127.0.0.1:8000/api/payment/payments/?student_id={student_id}').json()

    # Data Transformation Pattern
    data = {
        "student_info": student,
        "library_status": library,
        "payment_history": payment
    }

    # Message Routing Pattern (decides where to call)
    return Response(data)