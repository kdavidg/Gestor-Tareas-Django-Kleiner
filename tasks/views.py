from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import TaskList, Task
import json
@csrf_exempt
def lists_view(request):
    if request.method == "GET":
        lists = TaskList.objects.all()
        data = [{"id": l.id, "name": l.name, "created_at": l.created_at} for l in lists]
        return JsonResponse(data, safe=False)

    elif request.method == "POST":
        body = json.loads(request.body)
        new_list = TaskList.objects.create(name=body["name"])
        return JsonResponse({"id": new_list.id, "name": new_list.name}, status=201)
@csrf_exempt
def delete_list(request, list_id):
    if request.method == "DELETE":
        try:
            task_list = TaskList.objects.get(id=list_id)
            task_list.delete()
            return JsonResponse({"message": "List deleted"})
        except TaskList.DoesNotExist:
            return JsonResponse({"error": "List not found"}, status=404)
@csrf_exempt
def tasks_view(request, list_id):
    try:
        task_list = TaskList.objects.get(id=list_id)
    except TaskList.DoesNotExist:
        return JsonResponse({"error": "List not found"}, status=404)

    if request.method == "GET":
        tasks = task_list.tasks.all()
        data = [{
            "id": t.id,
            "title": t.title,
            "completed": t.completed,
            "created_at": t.created_at
        } for t in tasks]
        return JsonResponse(data, safe=False)

    elif request.method == "POST":
        body = json.loads(request.body)
        task = Task.objects.create(
            title=body["title"],
            task_list=task_list
        )
        return JsonResponse({"id": task.id, "title": task.title}, status=201)
@csrf_exempt
def task_detail(request, list_id, task_id):
    try:
        task = Task.objects.get(id=task_id, task_list_id=list_id)
    except Task.DoesNotExist:
        return JsonResponse({"error": "Task not found"}, status=404)

    if request.method == "PATCH":
        body = json.loads(request.body)
        task.completed = body.get("completed", task.completed)
        task.save()
        return JsonResponse({"message": "Task updated"})

    elif request.method == "DELETE":
        task.delete()
        return JsonResponse({"message": "Task deleted"})