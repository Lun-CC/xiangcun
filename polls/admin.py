from django.contrib import admin

# Register your models here.
from .models import Question, Answer, Villager, VillagerOF, Village, villageroff,postfloor, replyfloor
admin.site.register(Question)
admin.site.register(Answer)
admin.site.register(Villager)
admin.site.register(VillagerOF)
admin.site.register(Village)
admin.site.register(villageroff)
admin.site.register(postfloor)
admin.site.register(replyfloor)
admin.site.site_header = "村务管理系统后台管理"
