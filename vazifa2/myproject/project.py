from django.http import HttpResponse

def add(request):
    a, b = 5, 7
    result = a + b

    return HttpResponse(f"""
        <div style="
            font-family: Arial;
            text-align: center;
            margin-top: 100px;
        ">
            <h1 style="color: green;">🧮 Yig'indi hisoblash</h1>

            <div style="
                display: inline-block;
                padding: 20px;
                border-radius: 10px;
                box-shadow: 0 0 10px gray;
                font-size: 20px;
            ">
                {a} + {b} = <b style="color: blue;">{result}</b>
            </div>

            <p style="margin-top: 20px; color: gray;">
                Django calculator demo 🚀
            </p>
        </div>
    """)

def multiply(request):
    a, b = 4, 6
    result = a * b

    return HttpResponse(f"""
        <div style="text-align:center; font-family:Arial; margin-top:100px;">
            <h1 style="color:purple;">✖️ Ko'paytirish</h1>

            <div style="
                display:inline-block;
                padding:20px;
                border-radius:12px;
                box-shadow:0 0 10px gray;
                font-size:22px;
            ">
                {a} × {b} = <b style="color:green;">{result}</b>
            </div>
        </div>
    """)

def subtract(request):
    a, b = 10, 3
    result = a - b

    return HttpResponse(f"""
        <div style="text-align:center; font-family:Arial; margin-top:100px;">
            <h1 style="color:orange;">➖ Ayirish</h1>

            <div style="
                display:inline-block;
                padding:20px;
                border-radius:12px;
                box-shadow:0 0 10px gray;
                font-size:22px;
            ">
                {a} - {b} = <b style="color:red;">{result}</b>
            </div>
        </div>
    """)

def divide(request):
    a, b = 20, 5
    result = a / b

    return HttpResponse(f"""
        <div style="text-align:center; font-family:Arial; margin-top:100px;">
            <h1 style="color:blue;">➗ Bo'lish</h1>

            <div style="
                display:inline-block;
                padding:20px;
                border-radius:12px;
                box-shadow:0 0 10px gray;
                font-size:22px;
            ">
                {a} ÷ {b} = <b style="color:blue;">{result}</b>
            </div>
        </div>
    """)

def power(request):
    a = 3
    result = a ** 2

    return HttpResponse(f"""
        <div style="text-align:center; font-family:Arial; margin-top:100px;">
            <h1 style="color:darkblue;">🔢 Daraja</h1>

            <div style="
                display:inline-block;
                padding:20px;
                border-radius:12px;
                box-shadow:0 0 10px gray;
                font-size:22px;
            ">
                {a}² = <b style="color:purple;">{result}</b>
            </div>
        </div>
    """)