from django.urls import path

from . import views
from . import aichat

app_name = 'polls'

urlpatterns = [
    path("", views.index, name="index"),
    path('login/', views.login, name='login'),
    path('register/', views.register, name='register'),
    path('detail/<int:question_id>/', views.detail, name='detail'),
    path('logout/', views.logout, name='logout'),
    path('postquestion/', views.postquestion, name='postquestion'),
    path('villagerinfo/<int:villager_id>/', views.villagerinfo, name='villagerinfo'),
    path('bbs/', views.bbs, name='bbs'),
    path('postfloor/<int:post_id>/', views.postfloorpage, name='postfloorpage'),
    #path('replyfloor/<int:villager_id>/<int:postfloor_id>',views.replyfloorpage,name='replyfloorpage'),
    path('postfloor/',views.post_floor,name='postfloor'),
    path('aichat/', aichat.aichat, name='aichat'),
    path('like/', views.like_answer, name='like_answer'),
    path("like_post/", views.like_post, name="like_post"),
    #api
    path('api/city/list/', views.city_list),
    path('api/county/list/', views.county_list),
    path('api/township/list/', views.township_list),
    path('api/village/list/', views.village_list),

    path('api/user/register/', views.user_register),
    path('api/user/info/', views.user_info),

    path('api/post/create/', views.post_create),
    path('api/post/list/', views.post_list),
    path('api/post/detail/', views.post_detail),

    path('api/comment/list/', views.comment_list),
    path('api/comment/create/', views.comment_create),
]