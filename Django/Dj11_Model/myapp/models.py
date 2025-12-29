from django.db import models

# Create your models here.

# 기본적인 순서
# 1. models.Model 을 상속 받은 Model 클래스 생성  (models.py)
# __str__ 을 꼭 오버라이딩 하자

# 2. admin.py 에 등록 (admin 사용할 경우)

# 3. makemigrations  (DB 에 변경사항이 발생할때마다)
# 4. migrate

class Student(models.Model):
    # 기본적으로 NOT NULL 속성 부여됨.
    s_name = models.CharField(max_length=100)
    s_major = models.CharField(max_length=100)
    s_age = models.IntegerField(default=0)
    s_grade = models.IntegerField(default=0)
    s_gender = models.CharField(max_length=30, null=True)

    def __str__(self):
        return f'id:{self.id} {self.s_name}|{self.s_age}|{self.s_grade}|{self.s_gender}'
    
# -----------------------------------------------------------------
# One-to-one
# https://docs.djangoproject.com/en/5.2/topics/db/examples/one_to_one/


# 예제 시나리오
# Place - Restaurant 1:1    특정 맛집(Place) 의  메뉴 정보(Restaurant) (핫도그 판매여부, 피자 판매여부)
# Restaurant - Waiter 1:M   한 Restaurant 에는 여러 종업원이 종사한다.

class Place(models.Model):
    name = models.CharField(max_length=50)
    address = models.CharField(max_length=80)

    def __str__(self):
        return f'Place[name={self.name}, address={self.address}]'
    
class Restaurant(models.Model):
    place = models.OneToOneField(
        Place, # 1:1 참조할 Model
        on_delete=models.CASCADE, # 참조하는 부모 삭제시 자식도 같이 삭제
        primary_key=True, # FK 이면서 PK
    )
    serves_hot_dogs = models.BooleanField(default=False)
    serves_pizza = models.BooleanField(default=False)

    def __str__(self):
        return f'Restaurant[hot dog:{self.serves_hot_dogs}, pizza:{self.serves_pizza}, place={self.place.name}]'
    
class Waiter(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE,
                                   related_name='waiters')
    name = models.CharField(max_length=50)

    def __str__(self):
        return f'Waiter[name={self.name}, restaurant={self.restaurant}]'
    

# -----------------------------------------------------------------
# Many-to-one
# https://docs.djangoproject.com/en/5.2/topics/db/examples/many_to_one/

# 예제 시나리오
# 한명의 Reporter 는 여러개의 기사(Article) 을 작성 가능.  1:N 관계

class Reporter(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField()

    def __str__(self):
        return f'Reporter[name={self.first_name, self.last_name}, email={self.email}]'
    
class Article(models.Model):
    headline = models.CharField(max_length=100)
    pub_date = models.DateField()
    reporter = models.ForeignKey(Reporter, on_delete=models.CASCADE)

    def __str__(self):
        return f'Article[{self.headline} - {self.pub_date}, reporter={self.reporter.first_name}]'
    
    class Meta:
        ordering = ['headline'] # 목록 쿼리시 정렬 순서를 지정

# -----------------------------------------------------------------
# Many-to-Many
# https://docs.djangoproject.com/en/4.0/topics/db/examples/many_to_many/

# 예제 시나리오
# 하나의 출판물(Publication) 에는 여러개의 컨텐츠(Content) 가 담겨 있고
# 하나의 컨텐츠(Content) 는 여러개의 출판물(Publication) 에 실릴수 있다

# Model.ManyToManyField 사용

class Publication(models.Model):
    title = models.CharField(max_length=30)

    class Meta:
        ordering=['title']

    def __str__(self):
        return f'[id:{self.id}, title:{self.title}]'
    
class Content(models.Model):
    headline = models.CharField(max_length=100)
    publications = models.ManyToManyField(Publication)

    class Meta:
        ordering = ['headline']

    def __str__(self):
        return f'[id:{self.id}, headline{self.headline}]'