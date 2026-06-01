-- Таблица пользователей бота
CREATE TABLE IF NOT EXISTS users (
    vk_id BIGINT PRIMARY KEY,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    sex INT, -- 1 - женский, 2 - мужской
    age INT,
    city VARCHAR(100),
    current_offset INT DEFAULT 0 -- Для пагинации кандидатов
);

-- Таблица кандидатов (анкет)
CREATE TABLE IF NOT EXISTS candidates (
    id SERIAL PRIMARY KEY,
    vk_id BIGINT UNIQUE,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    profile_url VARCHAR(255),
    city VARCHAR(100)
);

-- Таблица фотографий кандидатов
CREATE TABLE IF NOT EXISTS photos (
    id SERIAL PRIMARY KEY,
    candidate_vk_id BIGINT REFERENCES candidates(vk_id) ON DELETE CASCADE,
    photo_url VARCHAR(255),
    owner_id BIGINT,
    photo_id BIGINT,
    likes_count INT DEFAULT 0
);

-- Таблица избранных (связь многие-ко-многим)
CREATE TABLE IF NOT EXISTS favorites (
    user_vk_id BIGINT REFERENCES users(vk_id) ON DELETE CASCADE,
    candidate_vk_id BIGINT REFERENCES candidates(vk_id) ON DELETE CASCADE,
    added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (user_vk_id, candidate_vk_id)
);

-- Индексы для ускорения поиска
CREATE INDEX IF NOT EXISTS idx_candidates_vk_id ON candidates(vk_id);
CREATE INDEX IF NOT EXISTS idx_favorites_user ON favorites(user_vk_id);