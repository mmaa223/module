import telebot

class LolModule:
    def __init__(self, bot, is_authorized_func):
        self.bot = bot
        self.is_authorized = is_authorized_func

    def register_handlers(self):
        """Регистрирует обработчики команд"""

        @self.bot.message_handler(commands=['lol'])
        def lol_command(message):
            """Отправляет и пересылает lol"""
            if not self.is_authorized(message.from_user.id):
                self.bot.reply_to(message, "⛔ Доступ запрещен.")
                return

            try:
                # Отправляем новое сообщение "lol"
                sent_message = self.bot.send_message(message.chat.id, "lol")
                
                # Пересылаем это же сообщение обратно пользователю
                self.bot.forward_message(
                    chat_id=message.chat.id,
                    from_chat_id=message.chat.id,
                    message_id=sent_message.message_id
                )
                
                # Дополнительно отправляем еще одно сообщение
                self.bot.send_message(message.chat.id, "😂 Переслал lol!")

            except Exception as e:
                self.bot.reply_to(message, f"❌ Ошибка: {str(e)}")

        @self.bot.message_handler(commands=['lol2'])
        def lol_advanced(message):
            """Расширенная версия с разными вариантами"""
            if not self.is_authorized(message.from_user.id):
                self.bot.reply_to(message, "⛔ Доступ запрещен.")
                return

            try:
                lol_variants = [
                    "lol",
                    "LOL",
                    "ЛОЛ",
                    "😂",
                    "🤣",
                    "lmao",
                    "LMAO"
                ]
                
                # Отправляем все варианты
                for variant in lol_variants:
                    sent_msg = self.bot.send_message(message.chat.id, variant)
                    
                    # Пересылаем каждый вариант
                    self.bot.forward_message(
                        chat_id=message.chat.id,
                        from_chat_id=message.chat.id,
                        message_id=sent_msg.message_id
                    )
                    
                self.bot.send_message(message.chat.id, "🎉 Вся коллекция lol переслана!")

            except Exception as e:
                self.bot.reply_to(message, f"❌ Ошибка: {str(e)}")

        @self.bot.message_handler(commands=['lolspam'])
        def lol_spam(message):
            """Спамит lol сообщениями"""
            if not self.is_authorized(message.from_user.id):
                self.bot.reply_to(message, "⛔ Доступ запрещен.")
                return

            try:
                # Получаем количество повторений (по умолчанию 5)
                parts = message.text.split()
                count = 5
                if len(parts) > 1:
                    try:
                        count = min(int(parts[1]), 20)  # Максимум 20 раз
                    except:
                        count = 5

                self.bot.send_message(message.chat.id, f"🔁 Запускаю lol спам {count} раз...")

                for i in range(count):
                    sent_msg = self.bot.send_message(
                        message.chat.id, 
                        f"lol {i+1}/{count}"
                    )
                    
                    # Пересылаем с задержкой
                    import time
                    time.sleep(0.5)
                    
                    self.bot.forward_message(
                        chat_id=message.chat.id,
                        from_chat_id=message.chat.id,
                        message_id=sent_msg.message_id
                    )
                    
                    time.sleep(0.5)

                self.bot.send_message(message.chat.id, "✅ Lol спам завершен!")

            except Exception as e:
                self.bot.reply_to(message, f"❌ Ошибка: {str(e)}")
