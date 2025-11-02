print("hello world")
#نمایش مستقیم متن با پرینت 

x=5
y = "hello world"
#متغیر ها در پایتون 

x= str(3)
y=int(3)
z = float(3)
print(x)
print(y)
print(z)
 3
 3
 3.0
 #نوع متغیر ها

 x=5
 y="john"
 print(type(x))
  print(type(y))
  #نوع متغیر را دریافت کنید 
     
     x, y, z = "orange", "banana", "cherry"
     print(x)
          print(y)
     print(z)
     #در یک خط میتوانید به چند متغیر مقدار بدهید


     x = y = z ="orange"
     print(x)
print(y)
print(z)
#یک مقدار برای چندین متغیر 


fruits = ["apple", "banana", "cherry"]
x , y,z= fruits
#میتوانیم مقادیر را در متغیر ها استخراج کنیم 


x="python"
print(x)
#پرینت اغلب برای خروجی دادن متغیر ها استفاده میشود 


x= "python"
y="is"
z="easy"
print(x, y, z)
#چندین متغیر را که با کاما از هم جداشده اند نمایش میدهد



#همچنین میتوان از + هم برای نمایش متغیر استفاده کرد 
x= "python"
y="is"
z="easy"
print(x + y + z)


#برای اعداد این کاراکتر+ به عنوان عملگر ریاضی عمل میکند 
x=10
y=50
print(x + y)

#ایجاد یک متغیر خارج از تابع و استفاده از ان داخل تابع که به ان متغیر سراسری میگویند 
x = "easy"
def myfunc():
    print(" python is " + x)
    myfunc()

    #ایجاد یک متغیر درون یک تابع و استفاده از ان در داخل تابع
    x= "awesome"

    def myfunc():
        x = "easy"
        print("python is " + x )
myfunc()
print("python is " + x )
#خروجی
#python is easy 
#python is awesome


#برای تغییر مقدار یک متغییر سراسری درون یک تابع ب استفاده از کلمه کلیدی global به متغیر اشاره کنید
x = "easy"
def myfunc():
    global x
x= "fantastic"

myfunc()
print ("python is" + x)

#PDF دوم

#با استفاده از تابع تایپ نوع متغیر را نشان میدهد
x = 5
print(type(x))

#نوع متغیر زمانی ک به ان مقدار میدهیم تعیین میشود
x = "Hello World"
#display x:
print(x)
#display the data type of x:
print(type(x))
#مثال دوم
x = frozenset({"apple", "banana", "cherry"})
print(x)
print(type(x))

#اعداددر پایتون
#x = 3+5j    Complex    
#x = 1     int
#x = 1.10    Float
#شما نمیتوانید نوع ان هارا تغییر دهید مثال 
#convert from int to float:
x = float(1)
#convert from float to int:
y = int(2.8)
#convert from int to complex:
z = complex(1)
print(x)
print(y)
print(z)
print(type(x))
print(type(y))
print(type(z))
#خروجی
1.0
0
1+0j

#رشته ها ارایه هستند
# مثال:
# کاراکتر را در موقعیت۱قرار بده(به یاد داشته باش که اولین کاراکتر موقعیت۰را دارد:)
a = "Hello, World!"
print(a[1])
#خروجی=e

# میتوانیم با استفاده از یک حلقه، کاراکترهای یک رشته
# را پیمایش کنیم
for x in "banana":
print(x)

# برای بدست آوردن طول یک رشته، از تابعlen()استفاده کنید
 a= "Hello, World!"
print(len(a)) 
#خروجی = 13

#پیدا کردن یک کلمه در  رشته
txt = "The best things in life are free!"
print("free" in txt)
#خروجی=true

#اندیس پایان و اندیس شروع
b = "Hello, World!"
print(b[2:5])
#خروجی=llo

b = "Hello, World!"
print(b[:5])
#خروجی =hello

b = "Hello, World!"
print(b[2:])
#خروجی=llo, world

b = "Hello, World!"
print(b[-5:-2])
#خروجی=orl

#متد های از پیش تعریف شده
# Upper Case تبدیل به حروف بزرگ
a = "Hello, World!"
print(a.upper())

# Lower Case تبدیل به حروف کوچیک
a = "Hello, World!"
print(a.lower())

# Remove Whitespace فضاهای خالی را حذف میکند 
a = " Hello, World! "
print(a.strip())

#ترکیب دو رشته
a = "Hello"
b = "World"
c = a + b
print(c)

#ترکیب رشته ها و اعداد 
age = 36
txt = f"My name is John, I am {age}"
print(txt)

#قالب بندی رشته ها در پایتون
txt = f"The price is {20 * 59} dollars"
print(txt)
#خروجی= the price is 1180 dollars

# قالب بندی رشته ها در پایتون
قالب بندی رشته ها در پایتون

x = 10
y = 20
result = f"The sum of {x} and {y} is {x + y}."
print(result) #
# Output: The sum of 10 and 20 is 30.

#برای وارد کردن کاراکتر هایی ک غیر مجازهستند از / باید استفاده کرد 
txt = 'It\'s alright.'
print(txt)
#خروجی = it's alright

txt = "Hello\tWorld!"
print(txt)
#خروجی= hello  world

txt = "Hello\nWorld!"
print(txt)
#خروجی= hello
#world

#مقادیر بولین true or false
print(10 > 9)   true
print(10 == 9)   false
print(10 < 9)     false

# عملگرهای حسابی پایتون
x = 5
y = 3
print(x + y)   =8

x = 12
y = 3
print(x / y)    =4


x = 15
y = 2
print(x // y)          =7

x = 5
y = 3
print(x - y)       =2

x = 5
y = 3
print(x * y)        =15

x = 2
y = 5
print(x ** y) #same as 2*2*2*2*2       =32

#عملگرهای انتساب پایتون
x = 5
print(x)     #5

x = 5
x += 3
print(x)       #=8

#عملگرهای مقایسهای پایتون
x = 5
y = 3
print(x == y)    #false

x = 5
y = 3
print(x != y)     #true

x = 5
y = 3
print(x >= y)     #true

# عملگرهای منطقی پایتون
x = 5
print(x > 3 and x < 10)     #true

x = 5
print(x > 3 or x < 4)    #true

x = 5
print(not(x > 3 and x < 10))    #false

# عملگرهای هویت پایتون
x = ["apple", "banana"]
y = ["apple", "banana"]
z = x
print(x is z)
print(x is y)
even if they have the same content
print(x == y)
#  true
#  false
#  true

# عملگرهای عضویت پایتون
عملگرهای عضویت پایتون
x = ["apple", "banana"]
print("banana" in x)
#true
x = ["apple", "banana"]
print("pineapple" not in x)
#true

عملگرهای بیتی پایتون
print(6 & 3) #2
print(6 | 3)  #7

# اولویت عملگرها
print((6 + 3) - (6 + 3))
