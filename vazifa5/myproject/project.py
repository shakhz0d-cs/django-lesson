from django.http import HttpResponse

def student1(request):
    return HttpResponse("""
        <h1>Student 1</h1>
        <p>Ism: Ali</p>
        <p>Ball: 90</p>
        <p>Status: 200 OK</p>
    """, status=200)

def student2(request):
    return HttpResponse("""
        <h1>Student 2</h1>
        <p>Ism: Vali</p>
        <p>Ball: 85</p>
        <p>Status: 200 OK</p>
    """, status=200)

def student3(request):
    return HttpResponse("""
        <h1>Student 3</h1>
        <p>Ism: Hasan</p>
        <p>Ball: 78</p>
        <p>Status: 200 OK</p>
    """, status=200)

def best_student(request):
    return HttpResponse("""
        <h1>Eng yaxshi student</h1>
        <p>Ali - 90 ball 🏆</p>
        <p>Status: 200 OK</p>
    """, status=200)

def result(request):
    return HttpResponse("""
        <h1>Natijalar</h1>
        <p>Barcha talabalar muvaffaqiyatli o‘tdi ✅</p>
        <ul>
            <li>Ali - 90</li>
            <li>Vali - 85</li>
            <li>Hasan - 78</li>
        </ul>
        <p>Status: 200 OK</p>
    """, status=200)