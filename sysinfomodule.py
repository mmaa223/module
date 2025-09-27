import os
import platform
import psutil
import datetime

class SystemInfoModule:
    def __init__(self, bot, is_authorized_func):
        self.bot = bot
        self.is_authorized = is_authorized_func

    def register_handlers(self):
        """Регистрирует обработчики команд"""

        @self.bot.message_handler(commands=['sysinfo'])
        def system_info(message):
            """Показывает системную информацию"""
            if not self.is_authorized(message.from_user.id):
                self.bot.reply_to(message, "⛔ Доступ запрещен.")
                return

            try:
                info = self.get_system_info()
                self.bot.reply_to(message, info, parse_mode='HTML')
            except Exception as e:
                self.bot.reply_to(message, f"❌ Ошибка получения информации: {str(e)}")

    def get_system_info(self):
        """Собирает системную информацию безопасным способом"""
        try:
            info_lines = []
            
            # Базовая информация о системе
            info_lines.append("🖥️ <b>СИСТЕМНАЯ ИНФОРМАЦИЯ</b>")
            info_lines.append("═" * 30)
            
            # Информация о платформе
            info_lines.append(f"<b>ОС:</b> {platform.system()} {platform.release()}")
            info_lines.append(f"<b>Версия:</b> {platform.version()}")
            info_lines.append(f"<b>Архитектура:</b> {platform.architecture()[0]}")
            info_lines.append(f"<b>Процессор:</b> {platform.processor()}")
            
            # Информация о процессоре
            try:
                cpu_percent = psutil.cpu_percent(interval=1)
                cpu_count = psutil.cpu_count()
                cpu_freq = psutil.cpu_freq()
                info_lines.append(f"<b>Ядра:</b> {cpu_count} ({cpu_percent}% загрузки)")
                if cpu_freq:
                    info_lines.append(f"<b>Частота CPU:</b> {cpu_freq.current:.0f} MHz")
            except:
                info_lines.append("<b>Информация о CPU:</b> недоступна")
            
            # Информация о памяти
            try:
                memory = psutil.virtual_memory()
                info_lines.append(f"<b>Память:</b> {self.bytes_to_gb(memory.used):.1f}GB / {self.bytes_to_gb(memory.total):.1f}GB ({memory.percent}%)")
            except:
                info_lines.append("<b>Память:</b> недоступна")
            
            # Информация о диске
            try:
                disk = psutil.disk_usage('/')
                info_lines.append(f"<b>Диск (C:):</b> {self.bytes_to_gb(disk.used):.1f}GB / {self.bytes_to_gb(disk.total):.1f}GB ({disk.percent}%)")
            except:
                try:
                    # Альтернативный способ для Windows
                    disk = psutil.disk_usage('C:\\')
                    info_lines.append(f"<b>Диск (C:):</b> {self.bytes_to_gb(disk.used):.1f}GB / {self.bytes_to_gb(disk.total):.1f}GB ({disk.percent}%)")
                except:
                    info_lines.append("<b>Диск:</b> недоступен")
            
            # Время работы системы
            try:
                boot_time = psutil.boot_time()
                uptime = datetime.datetime.now() - datetime.datetime.fromtimestamp(boot_time)
                info_lines.append(f"<b>Время работы:</b> {str(uptime).split('.')[0]}")
            except:
                info_lines.append("<b>Время работы:</b> недоступно")
            
            # Информация о сети (только базовая)
            try:
                net_io = psutil.net_io_counters()
                info_lines.append(f"<b>Сеть:</b> ↑{self.bytes_to_mb(net_io.bytes_sent):.1f}MB ↓{self.bytes_to_mb(net_io.bytes_recv):.1f}MB")
            except:
                info_lines.append("<b>Сеть:</b> недоступна")
            
            # Python информация
            info_lines.append("═" * 30)
            info_lines.append(f"<b>Python:</b> {platform.python_version()}")
            info_lines.append(f"<b>Рабочая папка:</b> {os.getcwd()}")
            
            return "\n".join(info_lines)
            
        except Exception as e:
            return f"❌ Ошибка при получении системной информации: {str(e)}"

    def bytes_to_gb(self, bytes_value):
        """Конвертирует байты в гигабайты"""
        return bytes_value / (1024 ** 3)

    def bytes_to_mb(self, bytes_value):
        """Конвертирует байты в мегабайты"""
        return bytes_value / (1024 ** 2)

# Дополнительный модуль для более детальной информации (по желанию)
class DetailedSystemModule:
    def __init__(self, bot, is_authorized_func):
        self.bot = bot
        self.is_authorized = is_authorized_func

    def register_handlers(self):
        """Регистрирует обработчики команд для детальной информации"""

        @self.bot.message_handler(commands=['sysdetail'])
        def system_detail(message):
            """Показывает детальную системную информацию"""
            if not self.is_authorized(message.from_user.id):
                self.bot.reply_to(message, "⛔ Доступ запрещен.")
                return

            try:
                info = self.get_detailed_info()
                # Разбиваем на части если сообщение слишком длинное
                if len(info) > 4000:
                    parts = [info[i:i+4000] for i in range(0, len(info), 4000)]
                    for part in parts:
                        self.bot.reply_to(message, part, parse_mode='HTML')
                else:
                    self.bot.reply_to(message, info, parse_mode='HTML')
            except Exception as e:
                self.bot.reply_to(message, f"❌ Ошибка получения информации: {str(e)}")

    def get_detailed_info(self):
        """Собирает детальную системную информацию"""
        try:
            info_lines = []
            info_lines.append("🔍 <b>ДЕТАЛЬНАЯ СИСТЕМНАЯ ИНФОРМАЦИЯ</b>")
            info_lines.append("═" * 40)
            
            # Детальная информация о CPU
            try:
                cpu_info = []
                cpu_percent = psutil.cpu_percent(interval=1, percpu=True)
                cpu_count = psutil.cpu_count()
                cpu_freq = psutil.cpu_freq()
                
                cpu_info.append(f"<b>Физические ядра:</b> {psutil.cpu_count(logical=False)}")
                cpu_info.append(f"<b>Логические ядра:</b> {cpu_count}")
                if cpu_freq:
                    cpu_info.append(f"<b>Частота:</b> {cpu_freq.current:.0f} MHz (макс: {cpu_freq.max:.0f} MHz)")
                
                info_lines.extend(cpu_info)
                info_lines.append("")
            except:
                info_lines.append("<b>CPU:</b> детальная информация недоступна")
                info_lines.append("")
            
            # Детальная информация о памяти
            try:
                memory = psutil.virtual_memory()
                swap = psutil.swap_memory()
                
                memory_info = [
                    "<b>ОЗУ (RAM):</b>",
                    f"  Использовано: {self.bytes_to_gb(memory.used):.2f} GB",
                    f"  Свободно: {self.bytes_to_gb(memory.available):.2f} GB",
                    f"  Всего: {self.bytes_to_gb(memory.total):.2f} GB",
                    f"  Загрузка: {memory.percent}%",
                    "<b>Файл подкачки:</b>",
                    f"  Использовано: {self.bytes_to_gb(swap.used):.2f} GB",
                    f"  Всего: {self.bytes_to_gb(swap.total):.2f} GB",
                    f"  Загрузка: {swap.percent}%"
                ]
                info_lines.extend(memory_info)
                info_lines.append("")
            except:
                info_lines.append("<b>Память:</b> детальная информация недоступна")
                info_lines.append("")
            
            # Информация о дисках
            try:
                info_lines.append("<b>ДИСКИ:</b>")
                partitions = psutil.disk_partitions()
                for partition in partitions[:3]:  # Ограничиваем 3 дисками
                    try:
                        usage = psutil.disk_usage(partition.mountpoint)
                        info_lines.append(
                            f"  {partition.device}: "
                            f"{self.bytes_to_gb(usage.used):.1f}GB / "
                            f"{self.bytes_to_gb(usage.total):.1f}GB "
                            f"({usage.percent}%)"
                        )
                    except:
                        continue
            except:
                info_lines.append("<b>Диски:</b> информация недоступна")
            
            return "\n".join(info_lines)
            
        except Exception as e:
            return f"❌ Ошибка при получении детальной информации: {str(e)}"

    def bytes_to_gb(self, bytes_value):
        """Конвертирует байты в гигабайты"""
        return bytes_value / (1024 ** 3)

# Пример использования в основном боте:
"""
# Установите зависимости:
# pip install psutil

import telebot
from system_info_module import SystemInfoModule, DetailedSystemModule

bot = telebot.TeleBot("YOUR_TOKEN")

def is_authorized(user_id):
    # Ваша логика проверки авторизации
    authorized_users = [123456789, 987654321]  # Замените на ваши ID
    return user_id in authorized_users

# Инициализация модулей
system_module = SystemInfoModule(bot, is_authorized)
detailed_module = DetailedSystemModule(bot, is_authorized)

# Регистрация обработчиков
system_module.register_handlers()
detailed_module.register_handlers()

bot.polling()
"""
