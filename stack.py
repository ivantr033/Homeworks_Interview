import email
import smtplib
import imaplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

class Stack:
    def __init__(self):
        """Инициализируем стек."""
        self.items = []

    def __str__(self):
        """Возвращает все элементы из стека."""
        return str(self.items)

    def is_empty(self):
        """Проверка стека на пустоту. Метод возвращает True или False"""
        return not self.items

    def push(self, item):
        """Добавляет новый элемент на вершину стека. Метод ничего не возвращает"""
        for i in item:
            self.items.append(i)

    def pop(self):
        """Удаляет верхний элемент стека. Стек изменяется. Метод возвращает верхний элемент стека"""
        return "Error: The stack is empty" if self.is_empty() else self.items.pop()

    def peek(self):
        """Возвращает верхний элемент стека, но не удаляет его. Стек не меняется"""
        return "Error: The stack is empty" if self.is_empty() else self.items[-1]

    def size(self):
        """Возвращает количество элементов в стеке"""
        return len(self.items)

    def clear(self):
        """Удалить все элементы из стека."""
        self.items = []

    def balanced(self):
        """Программа ожидает на вход строку со скобками.
        На выход сообщение: «Сбалансированно», если строка корректная,
        и «Несбалансированно», если строка составлена неверно."""
        stack_temp = []
        parenthesis = {'{': '}', '(': ')', '[': ']'}

        for i in self.items:
            if i in parenthesis:
                stack_temp.append(i)
            elif len(stack_temp) == 0 or i != parenthesis[stack_temp.pop()]:
                return 'Несбалансированно'

        return 'Сбалансированно' if len(stack_temp) == 0 else 'Несбалансированно'

class EmailClient:
    """Класс для работы с электронной почтой через Gmail"""
    GMAIL_SMTP = "smtp.gmail.com"
    GMAIL_IMAP = "imap.gmail.com"
    SMTP_PORT = 587

    def __init__(self, login: str, password: str):
        self.login = login
        self.password = password

    def send_email(self, recipients: list[str], subject: str, message: str) -> bool:
        """Отправка email сообщения."""
        try:
            msg = MIMEMultipart()
            msg['From'] = self.login
            msg['To'] = ', '.join(recipients)
            msg['Subject'] = subject
            msg.attach(MIMEText(message))

            smtp_server = smtplib.SMTP(self.GMAIL_SMTP, self.SMTP_PORT)
            # identify ourselves to smtp gmail client
            smtp_server.ehlo()
            # secure our email with tls encryption
            smtp_server.starttls()
            # re-identify ourselves as an encrypted connection
            smtp_server.ehlo()

            smtp_server.login(self.login, self.password)
            smtp_server.sendmail(self.login, recipients, msg.as_string())

            smtp_server.quit()

            return True

        except Exception as exception:
            print(f"Ошибка при отправке email: {exception}")
            return False

    def receive_email(self, header:str=None):
        """Получение email сообщений."""
        try:
            mail = imaplib.IMAP4_SSL(self.GMAIL_IMAP)
            mail.login(self.login, self.password)
            mail.list()
            mail.select("inbox")

            criterion = f'(HEADER Subject "{header}")' if header else 'ALL'
            search_result, data = mail.uid('search', '', criterion)

            if not data or not data[0]:
                print('Письма с указанным заголовком не найдены')
                mail.logout()
                return None

            # Получение последнего письма
            email_uids = data[0].split()
            if not email_uids:
                print('Не найдено ни одного письма')
                mail.logout()
                return None

            latest_email_uid = email_uids[-1]
            fetch_result, email_data = mail.uid('fetch', latest_email_uid, '(RFC822)')

            if not email_data or not email_data[0]:
                print('Ошибка при получении письма')
                mail.logout()
                return None

            # Парсинг сырого email
            raw_email = email_data[0][1]
            if isinstance(raw_email, bytes):
                raw_email = raw_email.decode('utf-8')

            email_message = email.message_from_string(raw_email)
            mail.logout()

            return email_message

        except Exception as exception:
            print(f"Ошибка при получении email: {exception}")
            return None


if __name__ == '__main__':
    # Пожалуйста, запустите файл «test_stack.py», чтобы проверить решения задач 1 и 2.

    email_client = EmailClient('your_email@gmail.com', 'your_app_password')
    send_success = email_client.send_email(['recipient@email.com'], 'Test Subject', 'Test Message')
    received_email_message = email_client.receive_email('Test Subject')