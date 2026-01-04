import ptbot
import os
from pytimeparse import parse


from dotenv import load_dotenv


load_dotenv()
TG_TOKEN = os.environ['TELEGRAM_TOKEN']
TG_CHAT_ID = os.environ['TG_CHAT_ID']


def notify_progress(secs_left, mes, question, bot):
    revers = parse(question)-secs_left
    message = 'Осталось {} \n {}'.format(secs_left,
                                         render_progressbar(parse(question),
                                                            revers))
    bot.update_message(TG_CHAT_ID, mes, message)


def wait(chat_id, question, bot):
    message_id = bot.send_message(TG_CHAT_ID, "Запускаем отсчет...")
    bot.create_countdown(parse(question), notify_progress,
                         mes=message_id, question=question, bot=bot)
    bot.create_timer(parse(question), choose, bot=bot)


def choose(bot):
    bot.send_message(TG_CHAT_ID, 'Время вышло')


def render_progressbar(total, iteration, prefix='', suffix='', length=30,
                       fill='█', zfill='░'):
    iteration = min(total, iteration)
    percent = "{0:.1f}"
    percent = percent.format(100 * (iteration / float(total)))
    filled_length = int(length * iteration // total)
    pbar = fill * filled_length + zfill * (length - filled_length)
    return '{0} |{1}| {2}% {3}'.format(prefix, pbar, percent, suffix)


def main():
    bot = ptbot.Bot(TG_TOKEN)
    bot.reply_on_message(wait, bot=bot)
    bot.run_bot()


if __name__ == '__main__':
    main()
