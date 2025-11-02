from PIL import Image, ImageDraw, ImageFont

name = "Maria"
user_id = 1122112
age = 21
image = "SS\IMG_8908.JPG"

card_Width = 600
card_hight = 300
background_color = (0, 0, 0)
#حطيناهم داخل قوسين لاننا نبغاهم يكونون قيمه وحده ليست قابله للتعديل وهذا مفهوم تيوبل
#we can do this size = (600, 300) and replace these values ب card_w, card_h
card = Image.new("RGB", (card_Width, card_hight), background_color)

person_img = Image.open(image)
#استخدمنا قوسين لاننا بنمرر قيمتين تيوبل الي هي العرض والارتفاع
person_img = person_img.resize((200,250))
#هنا طبعنا الصوره حقتنا بالصوره السوداء الي سويناها باستخدام 
#paste
card.paste(person_img, (20, 25))

#ImageDraw 
#يستخدم اذا تبغا تضيف اشياء داخل الصوره السوداء نص او رقم او حتى صوره 
draw = ImageDraw.Draw(card)

try:
    #هذي اداه تستخدم لانشاء كائن خط لكتابة النصوص على الصوره
    font = ImageFont.truetype("arial.ttf", 30)
except:
    font = ImageFont.load_default()

text_x = 250 #هذا يمثل المحور الأفقي للنص على البطاقة
#يعني: “من اليسار، كم بكسل أبدأ كتابة النص”.
#طبعا 250 بيكسل 

text_y = 60 #هذا يمثل المحور الرأسي للنص على البطاقة.
#يعني: “من الأعلى، كم بكسل أنزل النص”.

draw.text((text_x, text_y), f"Name: {name}", font=font, fill=(255,255,255))
#fill = هذا الي يحدد لون النص 
# front= | هذا شيء اساسي في اداة 
#draw.text 
# اما الي بعد اليساوي فذا نقدر نغيره بس لاننا من البدايه عرفناه بذا الاسم عادي
draw.text((text_x, text_y + 60), f"ID: {user_id}", font=font, fill=(255,255,255))
draw.text((text_x, text_y + 120), f"Age: {age}", font=font, fill=(255,255,255))

card.show()