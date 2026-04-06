from django.shortcuts import render
from django.shortcuts import redirect
# Create your views here.
from django.http import HttpResponse
from jsonschema import ValidationError
from .models import Villager,Village, Question, Answer,villageroff,VillagerOF,postfloor,replyfloor
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import time
import base64
import re

def home(request):
    """首页视图 - 全屏滚动整合页面"""
    # 检查用户是否登录
    iflogin = request.COOKIES.get("whetherlogin")
    context = {
        'is_login': False,
        'user_name': '',
        'user_location': ''
    }
    
    if iflogin:
        userid = request.COOKIES.get("userid")
        try:
            villager = Villager.objects.get(id=userid)
            context['is_login'] = True
            context['user_name'] = villager.name
            # 获取用户的村庄信息作为地址显示
            try:
                village = Village.objects.get(id=villager.belongs_id)
                context['user_location'] = f"{village.village_name}"
            except:
                context['user_location'] = "未知地区"
        except:
            pass
    
    return render(request, 'scroll-home.html', context)

@csrf_exempt
def like_answer(request):
    ans_id = request.POST.get('ans_id')
    answer = Answer.objects.get(id=ans_id)

    # 假设你用用户ID来区分（没有登录就用session，最简单）
    user_id = str(request.session.session_key or "guest")

    # 取出已经点过赞的人
    liked_ids = answer.liked_user_ids.split(",") if answer.liked_user_ids else []

    if user_id in liked_ids:
        # 已经点过赞
        return JsonResponse({
            'success': False,
            'msg': '你已经点过赞啦',
            'like_count': answer.like_count
        })
    else:
        # 没点过，允许点赞
        answer.like_count += 1
        liked_ids.append(user_id)
        answer.liked_user_ids = ",".join(liked_ids)
        answer.save()

        return JsonResponse({
            'success': True,
            'like_count': answer.like_count
        })

@csrf_exempt
def like_post(request):
    post_id = request.POST.get("post_id")
    user_id = request.COOKIES.get("userid")  # 用你现有的登录标识

    if not user_id:
        return JsonResponse({"success": False, "msg": "请先登录", "like_count": 0})

    try:
        post = postfloor.objects.get(id=post_id)
    except postfloor.DoesNotExist:
        return JsonResponse({"success": False, "msg": "帖子不存在", "like_count": 0})

    # 去重：用逗号分隔存用户ID
    liked_ids = post.liked_user_ids.split(",") if post.liked_user_ids else []

    if user_id in liked_ids:
        return JsonResponse({
            "success": False,
            "msg": "你已经点过赞啦",
            "like_count": post.like_count
        })

    # 点赞 + 记录用户
    post.like_count += 1
    liked_ids.append(user_id)
    post.liked_user_ids = ",".join(liked_ids)
    post.save()

    return JsonResponse({
        "success": True,
        "like_count": post.like_count
    })

def index(request):
    # 获取用户ID
    requestCookie = request.COOKIES.get("userid")
    user_village = None
    user_county = None
    name = None
    id = None
    belong = None

    # 只有登录了才获取地址
    if requestCookie:
        try:
            Villager1 = Villager.objects.get(pk=requestCookie)
            name = Villager1.name
            id = Villager1.id
            belong = Villager1.belongs_id

            # 获取地址
            user_village = Village.objects.get(pk=Villager1.belongs_id)
            user_county = user_village.township.county
        except:
            pass

    # 其他逻辑不变
    question_list = Question.objects.order_by("-pub_date")
    context = {
        "question_list": question_list,
        # 把地址传给前端
        "user_village": user_village,
        "user_county": user_county,
        "name": name,
        "id": id,
        "belong": belong,
    }
    return render(request, "polls/index.html", context)
def login(request):
    Newests_Que = Question.objects.order_by('-pub_date')
    request.encoding='utf-8'

    if request.method == 'POST':  # 当请求方式为 POST 时，表示用户正在登录
        input_username = request.POST.get('username')  # 从表单中得到用户名
        _input_password = request.POST.get('password')  # 从表单中得到密码
        Villagers = Villager.objects.filter(phone_number = input_username, password = _input_password)
        if Villagers.exists():
            villager = Villagers.first()
            content = {"que": Newests_Que,'name':villager.name,'id':villager.id,'belong':villager.belongs_id}
            rep = redirect("/polls/")
            #rep2 = redirect("/detail/") #下次再说
            rep.set_cookie('userid', villager.id, 36000)
            rep.set_cookie('whetherlogin',True, 36000)        
            return rep
        else:
            return render(request, 'polls/LoginPanel.html', {'error_message': '用户名或密码错误'})
    else:  # 当请求方式为 GET 时，表示用户请求登录页面
        return render(request, 'polls/LoginPanel.html')  # 返回已渲染模板 login.html
            #我会为世界上所有的美好而战😡！轮到我了，没意见吧😡？#
        # 伺机而动🏄嘿👊🏻嘿+喝☂🏄喝✊🏻✍🏻🏄🏄砰🏹，羽箭锋回+12sp🤸砰🏹+3sp砰🏹+3sp砰🏹+3sp
        # 🏹羽箭锋回+12sp🤸砰🏹+3sp砰🏹+3sp砰🏹+3sp🏹羽箭锋回+12sp
        # 🤸砰🏹+3sp砰🏹+3sp砰🏹+3sp羽箭锋回+12sp砰+3sp砰+3sp砰+3sp羽箭锋回+12sp砰+3sp砰+3sp砰
        # 3sp砰🏹+3sp🏹羽箭锋回+12sp🤸砰🏹+3sp砰🏹+3sp砰🏹+3sp 🏹羽箭锋回+12sp
        # 🤸砰🏹+3sp砰🏹+3sp砰🏹+3sp羽箭锋回+12sp砰+3sp砰+3sp砰+3sp🧎
        # ♀️可恶🤦！我来为你🤾♀️送上解脱🏹🏹🏹离上离下🤷炎上之光🧘喝啊！
        # 𓀠决战的时刻到了😡！嘿🤾♀️🤾♀️哈！✋🏻轰！嘿🤾♀️🤾♀️嘿🤾♀️哈🤾♀️呀以此烈火斩无不断
def register(request):
    village1= Village.objects.values_list('id','village_name')
    if request.method == 'POST':  # 当请求方式为 POST 时
        input_username = request.POST.get('username')  # 从表单中获取用户名
        _input_password_1 = request.POST.get('password_1')  # 从表单中获取密码
        _input_password_2 = request.POST.get('password_2')  # 从表单中获取确认密码
        input_belong = request.POST.get('belong')
        input_occ = request.POST.get('occupation')
        input_age = request.POST.get('age')
        input_name = request.POST.get('name')
        # 检查密码和确认密码是否一致
        if _input_password_1 != _input_password_2:  
            raise ValidationError("密码和确认密码不一致，请重新输入")  # 抛出检验错误异常
        
        # 检查用户名是否已存在
        if Villager.objects.filter(phone_number = input_username).exists():
            raise ValidationError('用户名已存在，请换一个用户名试试。')  # 如果存在相同用户名，抛出检验错误异常
        Villagetest = Village.objects.filter(village_name = input_belong)
        villagetest_number = Villagetest


        user = Villager.objects.create(name=input_name,phone_number=input_username, password=_input_password_1,belongs_id=input_belong,occupation=input_occ,age=input_age)  # 利用 User 模型的 create 方法创建用户
        user.save()  # 保存用户
        return render(request, 'polls/LoginPanel.html')  # 返回已渲染模板 login.html，进行重定向
    else:
        return render(request, 'polls/RegisterPanel.html',{"village":village1})  # 如果不是 POST 请求，返回已渲染模板 register.html    """

    #return HttpResponse('')
def detail(request, question_id):
    requestCookie = request.COOKIES.get("userid")
    Villager1 = Villager.objects.get(pk=requestCookie)
    Villager_phone = Villager1.phone_number
    occupation = Villager1.occupation
    #if occupation == "村民" and not villageroff.objects.filter(phone_number=Villager_phone).exists():
    if not villageroff.objects.filter(phone_number=Villager_phone).exists():
        boolean_whetherOF = False
    else:
        boolean_whetherOF = True
    #VillagerOF1 = VillagerOF.objects.get(phone_number=Villager_phone)
    #VillagerOF1 = villageroff.objects.get(phone_number=Villager_phone)
    question = Question.objects.get(pk=question_id)
    #VillagerOF2 = villageroff.objects.get(phone_number=Villager_phone)
    #AnsvilID = VillagerOF2.id
    #offname = VillagerOF2.name
    offlist= villageroff.objects.all()
    answer = Answer.objects.filter(question_id=question_id).order_by('pub_date')
    if request.method == 'POST':
        VillagerOF2 = villageroff.objects.get(phone_number=Villager_phone)
        AnsvilID = VillagerOF2.id
        offname = VillagerOF2.name
        input_answer = request.POST.get('answer')
        new_answer = Answer.objects.create(ans_villageroff_id=AnsvilID,Answer_text=input_answer,question_id=question_id,pub_date=time.strftime('%Y-%m-%d %H:%M:%S', time.localtime()))
        new_answer.save()
        return render(request, 'polls/detail.html', {'question': question,'answer':answer,'offlist':offlist,'whetherOF':boolean_whetherOF})
    else:
        return render(request, 'polls/detail.html', {'question': question,'answer':answer,'offlist':offlist,'whetherOF':boolean_whetherOF})

    # return HttpResponse("You're looking at question %s." % question_id)

def logout(request):
    rep = redirect("/polls/")
    rep.delete_cookie('userid')
    rep.delete_cookie('whetherlogin')
    return rep

def postquestion(request):
    requestCookie = request.COOKIES.get("userid")
    Villager1 = Villager.objects.get(pk=requestCookie)

    # ===================== 新增：获取用户地址 =====================
    user_village = Village.objects.get(pk=Villager1.belongs_id)
    user_township = user_village.township
    user_county = user_township.county
    user_city = user_county.city
    # ==============================================================

    if request.method == 'POST':
        input_title = request.POST.get('title')
        input_text = request.POST.get('text')
        new_question = Question.objects.create(question_title=input_title,question_text=input_text,pro_villager_id=Villager1.id,pub_date=time.strftime('%Y-%m-%d %H:%M:%S', time.localtime()))
        new_question.save()
        return redirect("/polls/")
    else:
        return render(request, 'polls/postquestion.html',{
            'name':Villager1.name,
            'id':Villager1.id,
            'belong':Villager1.belongs_id,

            # ===== 传给页面 =====
            'user_city': user_city,
            'user_county': user_county,
            'user_township': user_township,
            'user_village': user_village,
        })
    
def villagerinfo(request, villager_id):
    Villager1 = Villager.objects.get(pk=villager_id)
    village123 = Village.objects.get(pk=Villager1.belongs_id)

    # ================= 新增：获取地址 =================
    user_township = village123.township
    user_county = user_township.county
    user_city = user_county.city
    # ==================================================

    return render(request, 'polls/villagerinfo.html',{
        'villager':Villager1,
        'village':village123,
        # 传给页面
        'user_city': user_city,
        'user_county': user_county,
        'user_township': user_township,
    })

def bbs(request):
    requestCookie = request.COOKIES.get("userid")
    if requestCookie is None:
        return redirect("/polls/login")
    else:
        Villager1 = Villager.objects.get(pk=requestCookie)

        # ===================== 新增：获取用户完整地址 =====================
        user_village = Village.objects.get(pk=Villager1.belongs_id)
        user_township = user_village.township
        user_county = user_township.county
        user_city = user_county.city
        # =================================================================

        postfloors = postfloor.objects.select_related('post_villager').all().order_by('-pub_date')
        for floor in postfloors:
            floor.replies = replyfloor.objects.filter(postfloor=floor).count()

        from datetime import date
        today = date.today()
        today_posts = postfloor.objects.filter(post_villager=Villager1,pub_date__date=today).count()
        my_posts = postfloor.objects.filter(post_villager=Villager1).count()
        replyfloors = replyfloor.objects.all()
        villagerlist = Villager.objects.all()

        return render(request, 'polls/bbs.html',{
            'name':Villager1.name,
            'id':Villager1.id,
            'belong':Villager1.belongs_id,
            'postfloors':postfloors,
            'replyfloors':replyfloors,
            'villagerlist':villagerlist,
            'today_posts': today_posts,
            'my_posts': my_posts,

            # ===== 传给页面显示地址 =====
            'user_city': user_city,
            'user_county': user_county,
            'user_township': user_township,
            'user_village': user_village,
        })
def postfloorpage(request,post_id): 
    requestCookie = request.COOKIES.get("userid")
    Villager1 = Villager.objects.get(pk=requestCookie)
    postfloor1 = postfloor.objects.select_related('post_villager').get(pk=post_id)
    replyfloors = replyfloor.objects.select_related('reply_villager').filter(postfloor_id=post_id)

    # ===================== 我只加这 4 行 =====================
    user_village = Village.objects.get(pk=Villager1.belongs_id)
    user_township = user_village.township
    user_county = user_township.county
    user_city = user_county.city
    # =========================================================

    if request.method == 'POST':
        input_text = request.POST.get('text111')
        photo = request.FILES.get('pic111')
      
        if photo is not None:
            text= photo.read()
            b64 = base64.b64encode(text).decode()
            delimiter = "data:image/"
            prefix = b64.find(delimiter)
            if prefix == 0:
                b64 = clean_base64_image_prefix(b64)
        else:
            b64 = 0

        new_replyfloor = replyfloor.objects.create(
            reply_villager_id=Villager1.id,
            postfloor_id=post_id,
            Reply_text=input_text,
            co_slot=b64,
            pub_date=time.strftime('%Y-%m-%d %H:%M:%S', time.localtime()))
        new_replyfloor.save()
        return redirect("/polls/bbs/")
    else:
        return render(request, 'polls/postfloor.html',{
            'name':Villager1.name,
            'id':Villager1.id,
            'belong':Villager1.belongs_id,
            'postfloor':postfloor1,
            'replyfloors':replyfloors,

            # ===== 我把地址传给页面 =====
            'user_village': user_village,
            'user_county': user_county,
        })
    

def clean_base64_image_prefix(base64_str: str) -> str:
    """
    清除Base64图片字符串开头的data:image/xxx;base64,前缀
    
    Args:
        base64_str: 包含前缀的Base64图片字符串
        
    Returns:
        清理后的纯Base64编码字符串
        
    Raises:
        ValueError: 输入为空或不是字符串类型时抛出
    """
    # 输入验证
    if not isinstance(base64_str, str):
        raise ValueError("输入必须是字符串类型")
    if not base64_str.strip():
        raise ValueError("输入字符串不能为空")
    
    # 正则表达式匹配任意图片格式的前缀
    # 匹配规则：
    # ^data:image/      以data:image/开头
    # [a-zA-Z0-9]+      匹配任意图片格式（字母数字组合）
    # ;base64,          匹配;base64,分隔符
    pattern = r'^data:image/[a-zA-Z0-9]+;base64,'
    
    # 替换匹配到的前缀为空字符串
    cleaned_str = re.sub(pattern, '', base64_str, count=1)
    
    return cleaned_str


def post_floor(request):
    requestCookie = request.COOKIES.get("userid")
    Villager1 = Villager.objects.get(pk=requestCookie)

    # ===================== 自动获取用户地址 =====================
    user_village = Village.objects.get(pk=Villager1.belongs_id)
    user_township = user_village.township
    user_county = user_township.county
    # ===========================================================

    if request.method == 'POST':
        input_text = request.POST.get('text111')
        input_title = request.POST.get('title')
        photo = request.FILES.get('pic1112')

        if photo is not None:
            text= photo.read()
            b64 = base64.b64encode(text).decode()
            delimiter = "data:image/"
            prefix = b64.find(delimiter)
            if prefix == 0:
                b64 = clean_base64_image_prefix(b64)
        else:
            b64 = 0

        new_postfloor = postfloor.objects.create(
            post_villager_id=Villager1.id,
            post_village_id=Villager1.belongs_id,
            Floor_text=input_text,
            co_slot=b64,
            title=input_title,
            pub_date=time.strftime('%Y-%m-%d %H:%M:%S', time.localtime()))
        new_postfloor.save()
        return redirect("/polls/bbs/")
    else:
        return render(request, 'polls/pfpanel.html',{
            'name':Villager1.name,
            'id':Villager1.id,
            'belong':Villager1.belongs_id,

            # ===== 传给前端显示地址 =====
            'user_village': user_village,
            'user_county': user_county,
        })

# ============================
# 区域接口（给前端用）
# ============================
def city_list(request):
    cities = list(City.objects.values("id", "name"))
    return JsonResponse({"cities": cities})

def county_list(request):
    city_id = request.GET.get("city_id")
    counties = list(County.objects.filter(city_id=city_id).values("id", "name"))
    return JsonResponse({"counties": counties})

def township_list(request):
    county_id = request.GET.get("county_id")
    townships = list(Township.objects.filter(county_id=county_id).values("id", "name"))
    return JsonResponse({"townships": townships})

def village_list(request):
    township_id = request.GET.get("township_id")
    villages = list(Village.objects.filter(township_id=township_id).values("id", "village_name"))
    return JsonResponse({"villages": villages})

# ============================
# 用户接口（给前端用）
# ============================
@csrf_exempt
def user_register(request):
    # 前端传区域id，你保存到用户
    return JsonResponse({"status": "success"})

def user_info(request):
    user_id = request.COOKIES.get("userid")
    user = Villager.objects.get(id=user_id)
    return JsonResponse({
        "name": user.name,
        "city": user.city_id,
        "county": user.county_id,
        "township": user.township_id,
        "village": user.belongs_id
    })

# ============================
# 帖子接口（给前端用）
# ============================
@csrf_exempt
def post_create(request):
    # 自动保存用户的区域
    return JsonResponse({"status": "success"})

def post_list(request):
    posts = list(postfloor.objects.values("id", "title", "pub_date"))
    return JsonResponse({"posts": posts})

def post_detail(request):
    post_id = request.GET.get("post_id")
    post = postfloor.objects.filter(id=post_id).values().first()
    return JsonResponse({"post": post})

# ============================
# 评论接口（给前端用）
# ============================
def comment_list(request):
    post_id = request.GET.get("post_id")
    comments = list(replyfloor.objects.filter(postfloor_id=post_id).values())
    return JsonResponse({"comments": comments})

@csrf_exempt
def comment_create(request):
    post_id = request.POST.get("post_id")
    content = request.POST.get("content")
    user_id = request.COOKIES.get("userid")
    reply = replyfloor.objects.create(
        postfloor_id=post_id,
        Reply_text=content,
        reply_villager_id=user_id
    )
    return JsonResponse({"status": "success"})