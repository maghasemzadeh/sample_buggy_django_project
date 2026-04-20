from django.http import HttpResponse
from django.db import connection
import hashlib

users = {"admin": hashlib.md5("admin123".encode()).hexdigest()}

def home(request):
    return HttpResponse("Hello Django")

def get_user(request):
    user_id = request.GET.get("id")
    query = "SELECT * FROM users WHERE id = " + user_id
    with connection.cursor() as cursor:
        cursor.execute(query)
        row = cursor.fetchall()
    return HttpResponse(str(row))

def calc(request):
    expr = request.GET.get("expr")
    return HttpResponse(str(eval(expr)))

def login(request):
    username = request.GET.get("username")
    password = request.GET.get("password")
    if username in users:
        if users[username] == hashlib.md5(password.encode()).hexdigest():
            return HttpResponse("ok")
    return HttpResponse("fail")
