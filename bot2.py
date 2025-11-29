import telebot
import random
bot = telebot.TeleBot("token")

facts = ["Переходите на многоразовые вещи: Используйте многоразовые сумки, бутылки, стаканы и контейнеры вместо одноразовых пластиковых изделий.",
         "Сортируйте мусор: Разделяйте отходы (пластик, стекло, бумагу, металл) и сдавайте их в специальные пункты приема для переработки.",
         "Правильно утилизируйте опасные отходы: Батарейки, лампочки и электронику следует сдавать в специальные пункты, чтобы предотвратить загрязнение почвы и воды тяжелыми металлами.",
         "Экономьте ресурсы: Выключайте воду, когда чистите зубы, и свет, когда выходите из комнаты. Полностью загружайте стиральную машину.",
         "Поддерживайте природу: Сажайте деревья и растения, они помогают очищать воздух. Участвуйте в акциях по уборке территорий и не оставляйте мусор на природе.",
         "Делитесь знаниями: Рассказывайте друзьям и близким о важности экологичного образа жизни и вдохновляйте их."]




@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, f'Привет! Я бот {bot.get_me().first_name}!(/hello, /bye, /plastic, /glass, /metal, /organics, /clear)')


@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")


@bot.message_handler(commands=['clear'])
def send_clear(message):
    bot.reply_to(message, f"совет: {random.choice(facts)}")


@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")

@bot.message_handler(commands=['plastic'])
def send_plastic(message):
    bot.reply_to(message, "от 100 до 1000 лет, а пластиковые бутылки – около 450 лет. В отличие от многих других материалов, пластик не подвергается биологическому разложению")


@bot.message_handler(commands=['glass'])
def send_glass(message):
    bot.reply_to(message, "Стекло разлагается более 1000 лет, но оно не разлагается полностью, а разрушается на мелкие осколки, которые сохраняются в природе очень долго.")


@bot.message_handler(commands=['metal'])
def send_metal(message):
    bot.reply_to(message, "Металл разлагается сотни лет, и время зависит от типа металла и условий окружающей среды.")    


@bot.message_handler(commands=['organics'])
def send_organics(message):
    bot.reply_to(message, "пищевые отходы, такие как остатки фруктов и овощей, разлагаются за 1–6 месяцев.")    

bot.polling()