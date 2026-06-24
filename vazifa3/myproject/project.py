from django.http import HttpResponse

def upper(request):
    s = "django"
    return HttpResponse(f"UPPER: {s.upper()}")

def lower(request):
    s = "DJANGO"
    return HttpResponse(f"lower: {s.lower()}")

def length(request):
    s = "hello"
    return HttpResponse(f"length: {len(s)}")

def reverse(request):
    s = "python"
    return HttpResponse(f"reverse: {s[::-1]}")

def concat(request):
    a = "Hello"
    b = "World"
    return HttpResponse(f"concat: {a + ' ' + b}")