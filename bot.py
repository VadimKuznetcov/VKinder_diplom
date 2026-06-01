import vk_api
from vk_api.keyboard import VkKeyboard, VkKeyboardColor

def get_candidate_keyboard():
    """Создаёт клавиатуру с кнопками действий"""
    keyboard = VkKeyboard(one_time=False)
    keyboard.add_button("❤️ В избранное", color=VkKeyboardColor.POSITIVE)
    keyboard.add_line()
    keyboard.add_button("🔄 Следующий", color=VkKeyboardColor.PRIMARY)
    keyboard.add_line()
    keyboard.add_button("⭐ Мои избранные", color=VkKeyboardColor.SECONDARY)
    return keyboard.get_keyboard()

def send_candidate_profile(vk_api_instance, user_id, candidate, photos):
    """Отправляет анкету кандидата с фотографиями"""

    # Формируем строку вложений, разделённых запятой
    # Пример: "photo12345_67890,photo12345_67891"
    attachments = ",".join([p["attachment"] for p in photos])

    profile_url = f"https://vk.com/{candidate.get('domain', f'id{candidate["id"]}')}"

    message_text = (
        f"👤 {candidate['first_name']} {candidate.get('last_name', '')}\n"
        f"🔗 Профиль: {profile_url}\n"
        f"📸 Фотографий показано: {len(photos)}"
    )

    try:
        vk_api_instance.method("messages.send", {
            "user_id": user_id,
            "message": message_text,
            "attachment": attachments,
            "keyboard": get_candidate_keyboard(),
            "random_id": 0  # 0 допускается для сообщений от имени сообщества
        })
        print(f"Анкета успешно отправлена пользователю {user_id}")
    except vk_api.exceptions.ApiError as e:
        # Здесь будет ошибка, если метод messages.send временно недоступен из-за техработ
        print(f"Ошибка VK API при отправке сообщения: {e}")
        if "Technical work" in str(e) or "Технические работы" in str(e):
            print("⚠️ Внимание: Метод messages.send временно недоступен на стороне ВКонтакте.")

# Пример использования:
# vk = vk_api.VkApi(token="YOUR_TOKEN").get_api()
# send_candidate_profile(vk, user_id=123456789, candidate={...}, photos=[{...}, {...}])