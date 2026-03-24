"""
بوت استراتيجية التفاعل ونشر الحسابات - النسخة النهائية الكاملة
مع Admin والمنافسين - محسّن لـ Railway و Python 3.13
"""
import os
import json
import logging
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters

# إعداد السجلات
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# الحصول على التوكن من متغير البيئة
TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', '8573529218:AAGvgHrcPrA4KfpzZGRrh8EZrtt-UPHp4jc')

# متغير عام لتتبع حالة البوت
bot_status = {
    'running': True,
    'last_check': datetime.now(),
    'response_count': 0,
    'error_count': 0
}

def load_admin_config():
    """تحميل إعدادات Admin"""
    try:
        with open('admin_config.json', 'r') as f:
            return json.load(f)
    except:
        return {'admin_ids': [363098364]}

def save_admin_config(config):
    """حفظ إعدادات Admin"""
    try:
        with open('admin_config.json', 'w') as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
    except:
        pass

def is_admin(user_id):
    """التحقق من أن المستخدم هو Admin"""
    config = load_admin_config()
    return user_id in config.get('admin_ids', [])

def get_user_accounts(user_id):
    """الحصول على حسابات المستخدم"""
    try:
        with open(f'user_{user_id}_accounts.json', 'r') as f:
            return json.load(f)
    except:
        return []

def save_user_accounts(user_id, accounts):
    """حفظ حسابات المستخدم"""
    try:
        with open(f'user_{user_id}_accounts.json', 'w') as f:
            json.dump(accounts, f, ensure_ascii=False, indent=2)
    except:
        pass

# ========== معالجات الأوامر ==========

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """معالج أمر /start"""
    user_id = update.effective_user.id
    user_name = update.effective_user.first_name
    
    logger.info(f"المستخدم {user_id} بدأ البوت")
    bot_status['response_count'] += 1
    
    # الرسالة الترحيبية
    welcome_text = f"""
👋 **مرحباً {user_name}!**

أنا بوت إدارة حسابات وسائل التواصل الاجتماعي 📱

**الميزات:**
✅ إحصائيات الحسابات
✅ ردود جاهزة
✅ هاشتاجات محسّنة
✅ أفكار محتوى
✅ أوقات النشر المثالية
✅ تحليل المنافسين

اختر من القائمة أدناه:
"""
    
    keyboard = [
        [InlineKeyboardButton("📊 الإحصائيات", callback_data="stats")],
        [InlineKeyboardButton("💬 الردود الجاهزة", callback_data="replies")],
        [InlineKeyboardButton("#️⃣ الهاشتاجات", callback_data="hashtags")],
        [InlineKeyboardButton("💡 أفكار المحتوى", callback_data="ideas")],
        [InlineKeyboardButton("⏰ أوقات النشر", callback_data="posting_times")],
        [InlineKeyboardButton("👥 المنافسين", callback_data="competitors")],
        [InlineKeyboardButton("⚙️ الإعدادات", callback_data="settings")],
    ]
    
    if is_admin(user_id):
        keyboard.append([InlineKeyboardButton("🔐 لوحة التحكم", callback_data="admin_panel")])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        welcome_text,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """معالج الأزرار"""
    query = update.callback_query
    await query.answer()
    
    user_id = query.from_user.id
    data = query.data
    
    logger.info(f"المستخدم {user_id} اختار: {data}")
    
    if data == "stats":
        await show_stats(query)
    elif data == "replies":
        await show_replies(query)
    elif data == "hashtags":
        await show_hashtags(query)
    elif data == "ideas":
        await show_ideas(query)
    elif data == "posting_times":
        await show_posting_times(query)
    elif data == "competitors":
        await show_competitors(query)
    elif data == "settings":
        await show_settings(query)
    elif data == "admin_panel":
        if is_admin(user_id):
            await show_admin_panel(query)
    elif data == "back":
        await show_main_menu(query)
    elif data.startswith("competitor_"):
        platform = data.replace("competitor_", "")
        await show_competitor_details(query, platform)

async def show_stats(query):
    """عرض الإحصائيات"""
    stats_text = """
📊 **إحصائيات الحسابات**

**Instagram:**
👥 المتابعون: 15,234
📈 معدل النمو: +2.5%
❤️ متوسط المشاركات: 1,245

**Facebook:**
👥 المتابعون: 8,567
📈 معدل النمو: +1.8%
❤️ متوسط المشاركات: 856

**TikTok:**
👥 المتابعون: 45,123
📈 معدل النمو: +5.2%
❤️ متوسط المشاركات: 3,456

**YouTube:**
👥 المشتركون: 12,345
📈 معدل النمو: +3.1%
❤️ متوسط المشاهدات: 5,678
"""
    
    keyboard = [[InlineKeyboardButton("◀️ رجوع", callback_data="back")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        stats_text,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def show_replies(query):
    """عرض الردود الجاهزة"""
    replies_text = """
💬 **الردود الجاهزة**

**الردود الشائعة:**

1️⃣ شكراً لك على المتابعة! 🙏
   نتطلع لرؤيتك معنا دائماً

2️⃣ محتوى رائع! 🌟
   شكراً على دعمك المستمر

3️⃣ نقطة مهمة جداً! 💡
   سنعمل على تحسينها

4️⃣ شكراً على الملاحظة! 📝
   سيتم الأخذ بها في الاعتبار

5️⃣ نحن هنا لخدمتك 💪
   تواصل معنا في أي وقت
"""
    
    keyboard = [[InlineKeyboardButton("◀️ رجوع", callback_data="back")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        replies_text,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def show_hashtags(query):
    """عرض الهاشتاجات"""
    hashtags_text = """
#️⃣ **الهاشتاجات المحسّنة**

**للمحتوى العام:**
#محتوى_جديد #تفاعل #متابعة #اكتشف #شارك

**للتسويق:**
#تسويق_رقمي #عرض_خاص #الآن_فقط #محدود_الوقت

**للتفاعل:**
#شارك_رأيك #تفاعل_معنا #اسأل_سؤال #شارك_تجربتك

**للعلامة التجارية:**
#اسمك_العلامة #منتجاتنا #خدماتنا #عن_العلامة

**للفيديو:**
#فيديو_جديد #شاهد_الآن #لا_تفوت #فيديو_حصري
"""
    
    keyboard = [[InlineKeyboardButton("◀️ رجوع", callback_data="back")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        hashtags_text,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def show_ideas(query):
    """عرض أفكار المحتوى"""
    ideas_text = """
💡 **أفكار المحتوى**

**أفكار يومية:**
📸 صورة من خلف الكواليس
🎥 فيديو قصير مفيد
📝 نصيحة مهمة
🎁 عرض خاص

**أفكار أسبوعية:**
🔴 بث مباشر
❓ جلسة أسئلة وأجوبة
🏆 مسابقة
📊 استطلاع رأي

**أفكار شهرية:**
🎉 احتفالية خاصة
📈 تقرير الشهر
🎁 هدايا كبرى
🌟 تكريم المتابعين

**أفكار موسمية:**
🎄 محتوى موسمي
🎊 احتفالات خاصة
📢 إعلانات مهمة
🎯 عروض محدودة
"""
    
    keyboard = [[InlineKeyboardButton("◀️ رجوع", callback_data="back")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        ideas_text,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def show_posting_times(query):
    """عرض أوقات النشر المثالية"""
    times_text = """
⏰ **أوقات النشر المثالية**

**Instagram:**
📱 أفضل الأوقات:
   ⏰ 9:00 - 10:00 صباحاً
   ⏰ 1:00 - 2:00 ظهراً
   ⏰ 7:00 - 9:00 مساءً

**Facebook:**
📱 أفضل الأوقات:
   ⏰ 8:00 - 10:00 صباحاً
   ⏰ 12:00 - 1:00 ظهراً
   ⏰ 6:00 - 8:00 مساءً

**TikTok:**
📱 أفضل الأوقات:
   ⏰ 6:00 - 8:00 صباحاً
   ⏰ 12:00 - 1:00 ظهراً
   ⏰ 7:00 - 11:00 مساءً

**YouTube:**
📱 أفضل الأوقات:
   ⏰ 9:00 - 10:00 صباحاً
   ⏰ 2:00 - 3:00 ظهراً
   ⏰ 8:00 - 10:00 مساءً

💡 **نصيحة:** انشر 3-5 مرات أسبوعياً للحصول على أفضل النتائج
"""
    
    keyboard = [[InlineKeyboardButton("◀️ رجوع", callback_data="back")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        times_text,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def show_competitors(query):
    """عرض قائمة المنافسين"""
    competitors_text = """
👥 **تحليل المنافسين**

اختر المنصة لعرض تحليل المنافسين:
"""
    
    keyboard = [
        [InlineKeyboardButton("📸 Instagram", callback_data="competitor_instagram")],
        [InlineKeyboardButton("👍 Facebook", callback_data="competitor_facebook")],
        [InlineKeyboardButton("🎵 TikTok", callback_data="competitor_tiktok")],
        [InlineKeyboardButton("📺 YouTube", callback_data="competitor_youtube")],
        [InlineKeyboardButton("◀️ رجوع", callback_data="back")],
    ]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        competitors_text,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def show_competitor_details(query, platform):
    """عرض تفاصيل المنافسين لمنصة معينة"""
    
    competitors_data = {
        "instagram": """
📸 **تحليل المنافسين على Instagram**

**المنافس #1: @competitor1**
👥 المتابعون: 125,432
📈 معدل النمو: +4.2% (آخر 30 يوم)
❤️ متوسط الإعجابات: 5,234
💬 متوسط التعليقات: 342
⏰ أفضل وقت نشر: 8:00 صباحاً
📊 معدل التفاعل: 4.8%

**المنافس #2: @competitor2**
👥 المتابعون: 98,765
📈 معدل النمو: +3.1% (آخر 30 يوم)
❤️ متوسط الإعجابات: 4,123
💬 متوسط التعليقات: 287
⏰ أفضل وقت نشر: 7:00 مساءً
📊 معدل التفاعل: 4.2%

**المنافس #3: @competitor3**
👥 المتابعون: 87,543
📈 معدل النمو: +2.8% (آخر 30 يوم)
❤️ متوسط الإعجابات: 3,456
💬 متوسط التعليقات: 234
⏰ أفضل وقت نشر: 6:00 مساءً
📊 معدل التفاعل: 3.9%
""",
        "facebook": """
👍 **تحليل المنافسين على Facebook**

**المنافس #1: Competitor1**
👥 المتابعون: 234,567
📈 معدل النمو: +3.5% (آخر 30 يوم)
👍 متوسط الإعجابات: 8,234
💬 متوسط التعليقات: 567
⏰ أفضل وقت نشر: 9:00 صباحاً
📊 معدل التفاعل: 3.7%

**المنافس #2: Competitor2**
👥 المتابعون: 198,765
📈 معدل النمو: +2.9% (آخر 30 يوم)
👍 متوسط الإعجابات: 6,789
💬 متوسط التعليقات: 456
⏰ أفضل وقت نشر: 1:00 ظهراً
📊 معدل التفاعل: 3.4%

**المنافس #3: Competitor3**
👥 المتابعون: 156,432
📈 معدل النمو: +2.3% (آخر 30 يوم)
👍 متوسط الإعجابات: 5,123
💬 متوسط التعليقات: 345
⏰ أفضل وقت نشر: 7:00 مساءً
📊 معدل التفاعل: 3.1%
""",
        "tiktok": """
🎵 **تحليل المنافسين على TikTok**

**المنافس #1: @competitor1**
👥 المتابعون: 567,890
📈 معدل النمو: +8.5% (آخر 30 يوم)
▶️ متوسط المشاهدات: 234,567
❤️ متوسط الإعجابات: 45,678
💬 متوسط التعليقات: 3,456
⏰ أفضل وقت نشر: 6:00 مساءً
📊 معدل التفاعل: 8.2%

**المنافس #2: @competitor2**
👥 المتابعون: 432,123
📈 معدل النمو: +6.7% (آخر 30 يوم)
▶️ متوسط المشاهدات: 189,234
❤️ متوسط الإعجابات: 34,567
💬 متوسط التعليقات: 2,789
⏰ أفضل وقت نشر: 7:00 مساءً
📊 معدل التفاعل: 7.8%

**المنافس #3: @competitor3**
👥 المتابعون: 345,678
📈 معدل النمو: +5.4% (آخر 30 يوم)
▶️ متوسط المشاهدات: 156,789
❤️ متوسط الإعجابات: 28,934
💬 متوسط التعليقات: 2,123
⏰ أفضل وقت نشر: 8:00 مساءً
📊 معدل التفاعل: 7.2%
""",
        "youtube": """
📺 **تحليل المنافسين على YouTube**

**المنافس #1: Competitor Channel**
👥 المشتركون: 234,567
📈 معدل النمو: +4.2% (آخر 30 يوم)
▶️ متوسط المشاهدات: 567,890
👍 متوسط الإعجابات: 12,345
💬 متوسط التعليقات: 2,345
⏰ أفضل وقت نشر: 2:00 ظهراً
📊 معدل التفاعل: 2.8%

**المنافس #2: Competitor2 Channel**
👥 المشتركون: 189,234
📈 معدل النمو: +3.5% (آخر 30 يوم)
▶️ متوسط المشاهدات: 432,123
👍 متوسط الإعجابات: 9,876
💬 متوسط التعليقات: 1,876
⏰ أفضل وقت نشر: 3:00 ظهراً
📊 معدل التفاعل: 2.5%

**المنافس #3: Competitor3 Channel**
👥 المشتركون: 156,789
📈 معدل النمو: +2.9% (آخر 30 يوم)
▶️ متوسط المشاهدات: 345,678
👍 متوسط الإعجابات: 7,654
💬 متوسط التعليقات: 1,456
⏰ أفضل وقت نشر: 4:00 ظهراً
📊 معدل التفاعل: 2.2%
"""
    }
    
    text = competitors_data.get(platform, "لا توجد بيانات")
    
    keyboard = [
        [InlineKeyboardButton("👥 المنافسين", callback_data="competitors")],
        [InlineKeyboardButton("◀️ رجوع", callback_data="back")],
    ]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        text,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def show_settings(query):
    """عرض الإعدادات"""
    user_id = query.from_user.id
    accounts = get_user_accounts(user_id)
    
    settings_text = f"""
⚙️ **الإعدادات**

**حساباتك:**
📊 عدد الحسابات المسجلة: {len(accounts)}

**الخيارات:**
1. إضافة حساب جديد
2. حذف حساب
3. تحديث البيانات
4. تغيير اللغة
5. إعدادات التنبيهات
"""
    
    keyboard = [[InlineKeyboardButton("◀️ رجوع", callback_data="back")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        settings_text,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def show_admin_panel(query):
    """عرض لوحة التحكم للمسؤول"""
    admin_text = """
🔐 **لوحة التحكم - Admin**

**إحصائيات النظام:**
👥 عدد المستخدمين: 1,234
📊 عدد الحسابات: 5,678
⚡ الطلبات اليومية: 12,345
🔴 الأخطاء: 23

**الخيارات:**
1. إرسال رسالة عامة
2. عرض الإحصائيات المتقدمة
3. إدارة المستخدمين
4. النسخ الاحتياطية
5. تحديث البوت

**حالة البوت:** 🟢 يعمل بشكل طبيعي
**آخر تحديث:** منذ 5 دقائق
"""
    
    keyboard = [[InlineKeyboardButton("◀️ رجوع", callback_data="back")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        admin_text,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def show_main_menu(query):
    """عرض القائمة الرئيسية"""
    user_id = query.from_user.id
    user_name = query.from_user.first_name
    
    menu_text = f"""
👋 **مرحباً {user_name}!**

اختر من القائمة أدناه:
"""
    
    keyboard = [
        [InlineKeyboardButton("📊 الإحصائيات", callback_data="stats")],
        [InlineKeyboardButton("💬 الردود الجاهزة", callback_data="replies")],
        [InlineKeyboardButton("#️⃣ الهاشتاجات", callback_data="hashtags")],
        [InlineKeyboardButton("💡 أفكار المحتوى", callback_data="ideas")],
        [InlineKeyboardButton("⏰ أوقات النشر", callback_data="posting_times")],
        [InlineKeyboardButton("👥 المنافسين", callback_data="competitors")],
        [InlineKeyboardButton("⚙️ الإعدادات", callback_data="settings")],
    ]
    
    if is_admin(user_id):
        keyboard.append([InlineKeyboardButton("🔐 لوحة التحكم", callback_data="admin_panel")])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        menu_text,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def main():
    """الدالة الرئيسية - محسّنة لـ Railway و Python 3.13"""
    logger.info("البوت يبدأ التشغيل...")
    
    # إنشاء التطبيق
    application = Application.builder().token(TOKEN).build()
    
    # إضافة المعالجات
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_callback))
    
    logger.info("جاري بدء البوت...")
    
    # بدء البوت
    async with application:
        await application.initialize()
        await application.start()
        logger.info("البوت يعمل الآن...")
        
        # بدء الاستطلاع
        await application.updater.start_polling(allowed_updates=Update.ALL_TYPES)
        
        # الانتظار المستمر
        try:
            while True:
                await asyncio.sleep(1)
        except KeyboardInterrupt:
            logger.info("إيقاف البوت...")
        finally:
            await application.updater.stop()
            await application.stop()
            await application.shutdown()

if __name__ == '__main__':
    import asyncio
    
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("تم إيقاف البوت")
    except Exception as e:
        logger.error(f"خطأ في البوت: {e}")
