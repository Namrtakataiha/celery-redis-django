
from django.shortcuts import render
from myclerypro.celery import add
from myapp.tasks import sub
from celery.result import AsyncResult

# Create your views here.
# def index(request):
#     print("result: ")
#     r1=add.delay(10,20)
#     print("addr1",r1)
#     r2=sub.delay(40,20)
#     print("sub",r2)

#     return render(request, "myapp/home.html")
# def index(request):
#     print("result: ")
#     r1=add.apply_async(args=[10,20])
#     print("addr1",r1)
#     r2=sub.apply_async(args=[40,20])
#     print("sub",r2)

#     return render(request, "myapp/home.html")
def index(request):
    result=add.delay(10,20)
    return render(request,"myapp/home.html",{'result':result})
def about(request):
    print("result: ")
    return render(request, "myapp/about.html")

def contact(request):
    print("result: ")
    return render(request, "myapp/home.html")



def check_result(request, task_id):
    result=AsyncResult(task_id)
    # print("ready: ",result.ready())
    # print("suuccessful: ",result.successful())
    # print("failed: ",result.failed())
    # print("get",result.get())
    return render(request, "myapp/result.html", {'result': result})
