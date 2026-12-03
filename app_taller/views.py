from django.http import HttpResponse

def inicio(request):
    return HttpResponse("<h1>Taller Django desplegado correctamente en PythonAnywhere</h1>")
