from django.http import HttpResponse
from .models import Employee
from django.shortcuts import render, get_object_or_404


# Create your views here.
def employee_list(request):
    data = Employee.objects.all()
    # Create a string of names joined by line breaks
    output = ", ".join([e.name for e in data]) # Replace .name with your actual field name
    return HttpResponse(f"<h1>Employee List:</h1><p>{output}</p>")


def employee_detail(request, pk):
    # 1. Fetch the employee or show a 404 page if the ID doesn't exist
    employee = get_object_or_404(Employee, pk = pk )
    
    # 2. Build the HTML string using the fields from your model
    response_html = f"""
        <h1>Employee Profile: {employee.name}</h1>
        <hr>
        <p><strong>Email:</strong> {employee.email}</p>
        <p><strong>Phone:</strong> {employee.phone}</p>
        <p><strong>Address:</strong> {employee.address}</p>
        <br>
        <a href="/employee/">Back to List</a>
    """
    
    # 3. Return the response (Note: No 'request' inside HttpResponse!)
    return HttpResponse(response_html)