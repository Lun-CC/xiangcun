
from django.db import models
import datetime
from django.utils import timezone

# 市
class City(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

# 县 / 区
class County(models.Model):
    name = models.CharField(max_length=100)
    city = models.ForeignKey(City, on_delete=models.CASCADE)
    def __str__(self):
        return self.name

# 乡镇 / 街道
class Township(models.Model):
    name = models.CharField(max_length=100)
    county = models.ForeignKey(County, on_delete=models.CASCADE)
    def __str__(self):
        return self.name

class Villager(models.Model):
    phone_number = models.CharField(max_length=15)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    password = models.CharField(max_length=100)
    occupation = models.CharField(max_length=100)
    city = models.ForeignKey(City, on_delete=models.CASCADE, null=True)
    county = models.ForeignKey(County, on_delete=models.CASCADE, null=True)
    township = models.ForeignKey(Township, on_delete=models.CASCADE, null=True)
    belongs = models.ForeignKey('Village',on_delete=models.CASCADE)
    def __str__(self):
        return self.name

class VillagerOF(models.Model):
    phone_number = models.CharField(max_length=15)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    password = models.CharField(max_length=100)
    occupation = models.CharField(max_length=100)
    city = models.ForeignKey(City, on_delete=models.CASCADE, null=True)
    county = models.ForeignKey(County, on_delete=models.CASCADE, null=True)
    township = models.ForeignKey(Township, on_delete=models.CASCADE, null=True)
    belongs = models.ForeignKey('Village',on_delete=models.CASCADE)
    def __str__(self):
        return self.name

class Village(models.Model):
    village_name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    population = models.IntegerField()
    township = models.ForeignKey(Township, on_delete=models.CASCADE, null=True)
    def __str__(self):
        return self.village_name
    

class Question(models.Model):
    question_title = models.CharField(max_length=200)
    question_text = models.CharField(max_length=2000)
    pub_date = models.DateTimeField("date published")
    pro_villager = models.ForeignKey(Villager,on_delete=models.CASCADE)
    co_slot = models.CharField(max_length=20000)
    def __str__(self):
        return self.question_title
    def was_published_recently(self):
        return self.pub_date >= timezone.now() - datetime.timedelta(days=1)
    
class villageroff(models.Model):
    phone_number = models.CharField(max_length=15)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    password = models.CharField(max_length=100)
    occupation = models.CharField(max_length=100)
    city = models.ForeignKey(City, on_delete=models.CASCADE, null=True)
    county = models.ForeignKey(County, on_delete=models.CASCADE, null=True)
    township = models.ForeignKey(Township, on_delete=models.CASCADE, null=True)
    

class Answer(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    Answer_text = models.CharField(max_length=2000)
    pub_date = models.DateTimeField("date published")
    co_slot = models.CharField(max_length=20000)
    Ans_villagerOF =models.CharField(max_length=100) #models.ForeignKey(VillagerOF,on_delete=models.CASCADE)
    ans_villageroff = models.ForeignKey(villageroff,on_delete=models.CASCADE,null=True)
    like_count = models.IntegerField(default=0)
    liked_user_ids = models.TextField(default="", blank=True)
    def __str__(self):
        return self.Answer_text
    
class postfloor(models.Model):
    post_village = models.ForeignKey(Village,on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    Floor_text = models.CharField(max_length=2000)
    pub_date = models.DateTimeField("date published")
    co_slot = models.CharField(max_length=20000)
    post_villager = models.ForeignKey(Villager,on_delete=models.CASCADE)
    like_count = models.IntegerField(default=0, verbose_name="点赞数")
    liked_user_ids = models.TextField(default="", blank=True, verbose_name="点赞用户ID")
    def __str__(self):
        return self.title

class replyfloor(models.Model):
    postfloor = models.ForeignKey(postfloor, on_delete=models.CASCADE)
    weather_reply = models.BooleanField(default=False)
    if_reply = models.CharField(max_length=100,default="N:A")
    Reply_text = models.CharField(max_length=2000)
    pub_date = models.DateTimeField("date published")
    co_slot = models.CharField(max_length=20000)
    reply_villager = models.ForeignKey(Villager,on_delete=models.CASCADE)
    def __str__(self):
        return self.Reply_text