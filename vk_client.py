import vk_api
from dotenv import load_dotenv
import os

load_dotenv()

class VKClient:
    def __init__(self):
        self.vk = vk_api.VkApi(token=os.getenv("VK_TOKEN"))
        self.api = self.vk.get_api()

    def get_user_profile(self, user_id):
        """Получает базовую информацию о пользователе для настройки фильтров"""
        response = self.api.users.get(user_ids=user_id, fields="sex, age, city")[0]
        return {
            "vk_id": user_id,
            "first_name": response.get("first_name"),
            "last_name": response.get("last_name"),
            "sex": response.get("sex"),
            "age": response.get("age"),
            "city": response.get("city", {}).get("title") if response.get("city") else ""
        }

    def search_candidates(self, user_profile, offset=0, count=1):
        """Ищет кандидатов по полу, возрасту и городу"""
        # Противоположный пол: 1 -> 2, 2 -> 1
        target_sex = 2 if user_profile["sex"] == 1 else 1

        # Параметры поиска
        search_params = {
            "sex": target_sex,
            "age_from": user_profile["age"] - 2,
            "age_to": user_profile["age"] + 3,
            "city": user_profile["city"],
            "has_photo": 1,
            "offset": offset,
            "count": count,
            "fields": "photo_max, domain"
        }

        response = self.api.users.search(**search_params)
        return response.get("items", [])

    def get_top_photos(self, candidate_vk_id, owner_id, count=3):
        """Получает топ-3 фото профиля по количеству лайков"""
        try:
            photos = self.api.photos.get(owner_id=owner_id, album_id="profile", photo_sizes=1, count=20)
            items = photos.get("items", [])

            # Сортируем по убыванию лайков
            sorted_photos = sorted(
                items,
                key=lambda x: x.get("likes", {}).get("count", 0),
                reverse=True
            )[:count]

            result = []
            for p in sorted_photos:
                # Формируем attachment строку: photo{owner_id}_{photo_id}
                attachment_str = f"photo{owner_id}_{p['id']}"
                # Находим ссылку на самое большое фото
                photo_url = p.get("sizes")[-1]["url"]
                likes = p.get("likes", {}).get("count", 0)

                result.append({
                    "attachment": attachment_str,
                    "url": photo_url,
                    "likes": likes
                })
            return result
        except Exception as e:
            print(f"Ошибка при получении фото: {e}")
            return []