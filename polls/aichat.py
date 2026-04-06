from django.shortcuts import render
from django.shortcuts import redirect
# Create your views here.
from django.http import HttpResponse
from jsonschema import ValidationError
from .models import Villager,Village, Question, Answer,villageroff,VillagerOF,postfloor,replyfloor
import time
import base64
import re
from ollama import chat, ChatResponse

def aichat(request):
    # 获取登录用户
    userid = request.COOKIES.get("userid")
    if not userid:
        return redirect("/polls/login")
    
    villager = Villager.objects.get(pk=userid)
    
    # 获取地址信息
    user_village = Village.objects.get(pk=villager.belongs_id)
    user_township = user_village.township
    user_county = user_township.county
    user_city = user_county.city

    # 原来的逻辑不变 ↓
    if request.method == "POST":
        user_input = request.POST.get("msg")
        reply = get_ai_reply(user_input)
        return JsonResponse({"reply": reply})

    return render(request, "polls/aichat.html", {
        "name": villager.name,
        "id": villager.id,
        # 传递地址
        "user_city": user_city,
        "user_county": user_county,
        "user_township": user_township,
        "user_village": user_village,
    })
    
def process_user_input(user_input):

    response: ChatResponse = chat(model='qwen2', messages=[
  {
    'role': 'user',
    'content': user_input,
  },
])
    #print(response['message']['content'])
# or access fields directly from the response object
    return response.message.content


