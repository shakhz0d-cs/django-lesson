from django.http import HttpResponse

def home(request):
    return HttpResponse("""
        <h1>Bosh sahifa</h1>

        <p>Bizning platformamizga xush kelibsiz 👋✨</p>

        <p>Bu yerda siz zamonaviy texnologiyalar asosida yaratilgan qulay va tezkor xizmatlardan foydalanishingiz mumkin 🚀💻</p>

        <p>Biz har bir foydalanuvchi uchun sodda, tushunarli va samarali muhit yaratishga harakat qilamiz 😊</p>

        <p>Saytimiz doimiy ravishda yangilanib boradi 🔄 va sizga eng so‘nggi ma’lumotlarni taqdim etadi 📢</p>

        <p>Bu yerda siz o‘rganishingiz 📚, rivojlanishingiz 📈 va yangi imkoniyatlarni kashf etishingiz mumkin 🌍</p>

        <p>Biz sifat va qulaylikni birinchi o‘ringa qo‘yamiz ⭐️</p>

        <p>Har bir funksiyamiz foydalanuvchi ehtiyojidan kelib chiqib ishlab chiqilgan 🛠</p>

        <p>Agar sizga yordam kerak bo‘lsa 🤝, bizning jamoamiz doimo siz bilan birga 💙</p>

        <p>Bizni tanlaganingiz uchun rahmat 🙌</p>
    """)

def about(request):
    return HttpResponse("""
        <h1>Biz haqimizda</h1>

        <p>Biz zamonaviy texnologiyalar asosida ishlovchi platformamiz 💻✨</p>

        <p>Bizning maqsadimiz — foydalanuvchilarga eng qulay, tezkor va ishonchli xizmatlarni taqdim etish 🚀</p>

        <p>Jamoamiz doimiy ravishda yangi g‘oyalar ustida ishlaydi va tizimni rivojlantirib boradi 📈</p>

        <p>Biz sifat, xavfsizlik va foydalanuvchi tajribasini birinchi o‘ringa qo‘yamiz 🔐⭐</p>

        <p>Har bir loyiha foydalanuvchi ehtiyojiga qarab ishlab chiqiladi 🛠</p>

        <p>Bizning platforma orqali siz yangi bilimlar olishingiz va o‘sishingiz mumkin 📚🌍</p>

        <p>Agar savollaringiz bo‘lsa, biz har doim yordam berishga tayyormiz 🤝</p>

        <p>Bizni tanlaganingiz uchun rahmat 🙌💙</p>
    """)

def contact(request):
    return HttpResponse("""
        <h1>Aloqa</h1>

        <p>Biz bilan bog‘lanish uchun quyidagi ma’lumotlardan foydalaning 📞</p>

        <p>📍 Manzil: Toshkent, O‘zbekiston</p>

        <p>📧 Email: info@mysite.com</p>

        <p>📱 Telefon: +998 90 123 45 67</p>

        <p>🕒 Ish vaqti: Dushanba - Juma, 09:00 - 18:00</p>

        <p>Agar savollaringiz bo‘lsa, bizga bemalol murojaat qiling 🤝</p>

        <p>Biz har doim sizga yordam berishga tayyormiz 💙</p>
    """)

def services(request):
    return HttpResponse("""
        <h1>Xizmatlar</h1>

        <p>Biz sizga quyidagi xizmatlarni taklif qilamiz 🚀</p>

        <p>💻 Web sayt yaratish — zamonaviy va tezkor saytlar ishlab chiqamiz</p>

        <p>📱 Mobil ilovalar — Android va iOS uchun ilovalar yaratamiz</p>

        <p>🎨 UI/UX dizayn — chiroyli va foydalanuvchi uchun qulay dizaynlar</p>

        <p>⚙️ Backend xizmatlar — kuchli va xavfsiz server tizimlari</p>

        <p>📊 IT konsultatsiya — loyihangizni qanday rivojlantirish bo‘yicha yordam beramiz</p>

        <p>Biz har bir mijozga individual yondashamiz 🤝</p>

        <p>Sifat va ishonch bizning asosiy maqsadimiz ⭐</p>
    """)

def team(request):
    return HttpResponse("""
        <h1>Bizning Jamoa</h1>

        <p>Bizning jamoa professional va tajribali mutaxassislardan iborat 👨‍💻👩‍💻</p>

        <p>💻 Backend dasturchilar — server va tizimlarni ishlab chiqadi</p>

        <p>🎨 Frontend dasturchilar — chiroyli va qulay interfeys yaratadi</p>

        <p>📱 Mobile developerlar — mobil ilovalar ustida ishlaydi</p>

        <p>🧠 Designerlar — dizayn va UI/UX uchun javobgar</p>

        <p>⚙️ DevOps mutaxassislari — server va deploy jarayonlarini boshqaradi</p>

        <p>Biz bir jamoa bo‘lib sifatli va zamonaviy mahsulotlar yaratamiz 🚀</p>

        <p>Har bir a’zo o‘z ishida professional va mas’uliyatli 🤝</p>
    """)