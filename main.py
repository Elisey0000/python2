from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib
import os
from dotenv import load_dotenv


def main():
    load_dotenv()
    password = os.getenv("E_PASSWORD")
    server = smtplib.SMTP_SSL('smtp.yandex.ru:465')
    msg = MIMEMultipart()
    msg["From"] = "Eliseyshepov@yandex.ru"
    msg["To"] = "Eliseyshepov@yandex.ru"
    msg["Subject"] = "Test"
    module_complited = [
        'constract', 'введение в python', 'html/css', 'hvatit dostatochno' 
    ]
    module_processed = [
        'основы python', 'коммандная строка', 'github', 'hvatit dostatochno'
    ]
    time = "dolgo"
    text = f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. В процессе я выполнил модули: {module_complited}! Сейчас я работаю над модулями {module_processed}. Обучение мне нравится, я получил море знаний!"
    if not module_complited:
        text = f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. Сейчас я работаю над модулями {module_processed}. Пока что я улучшаю свои навыки и узнаю много нового!"
    msg.attach(MIMEText(text, "plain"))
    email = "Eliseyshepov@yandex.ru"
    server.login(email, password)
    server.sendmail(msg["From"], msg["To"], msg.as_string())
    server.quit()


if __name__ == '__main__':
    main()