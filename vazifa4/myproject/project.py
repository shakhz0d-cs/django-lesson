from django.http import HttpResponse

def numbers(request):
    nums = [1, 2, 3, 4, 5]

    return HttpResponse(
        f"""
        <h1>Numbers</h1>
        <p>{nums}</p>
        <p>Status: 200 OK</p>
        """,
        status=200
    )  


def even(request):
    nums = [1, 2, 3, 4, 5, 6]
    evens = [x for x in nums if x % 2 == 0]

    return HttpResponse(
        f"""
        <h1>Even Numbers</h1>
        <p>{evens}</p>
        <p>Status: 200 OK</p>
        """,
        status=200
    )


def max_number(request):
    nums = [10, 50, 30]
    result = max(nums)

    return HttpResponse(
        f"""
        <h1>Max Number</h1>
        <p>{result}</p>
        <p>Status: 200 OK</p>
        """,
        status=200
    )

def min_number(request):
    nums = [10, 50, 30]
    result = min(nums)

    return HttpResponse(
        f"""
        <h1>Min Number</h1>
        <p>{result}</p>
        <p>Status: 200 OK</p>
        """,
        status=200
    )


def sum_numbers(request):
    nums = [1, 2, 3, 4]
    result = sum(nums)

    return HttpResponse(
        f"""
        <h1>Sum Numbers</h1>
        <p>{result}</p>
        <p>Status: 200 OK</p>
        """,
        status=200
    )