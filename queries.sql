-- Домашнє завдання 7: запити до бази моєї програми
-- Програма: ОблікКлуб
-- База: club_revenue.db
-- Над кожним запитом: що питаємо і що вийшло (коротко, 1–2 рядки результату).

-- ===== C1. Три SELECT з WHERE, ORDER BY або LIMIT =====

-- 1) Питання: Викладачі з локації "Центр"
--    Результат: 5 призвіщ 
SELECT name FROM teachers WHERE location = 'Центр';

-- 2) Питання: Виведення предметів за зменшенням ціни за заняття
--    Результат: 13 рядків, перший рядок: Садочок неповного дня	500, останній: Футбол	100
SELECT name, price_per_lesson FROM subjects ORDER BY price_per_lesson DESC;

-- 3) Питання: Перших 5 предмети за зменшенням кількості занять на тиждень
--    Результат: 5 рядків, перший рядок: Садочок неповного дня	5, останній: Робототехніка	2
SELECT name, times_per_week FROM subjects ORDER BY times_per_week DESC LIMIT 5;

-- ===== C2. ТРИ JOIN =====

-- 4) INNER JOIN. Питання: Скільки дітей вивчає матматику
--    Результат: Математика	30
SELECT s.name AS subject, SUM(ts.children_count)AS children_count  
FROM teacher_subjects AS ts
JOIN subjects AS s ON s.id = subject_id
WHERE s.name = 'Математика';

-- 5) INNER JOIN. Питання: Виведення мысячкного виторга для кожного викладача за зменшенням суми
--    Результат:15 строк, перший запис: Узенченко Кристина	156216, 
--                        останній: Лисенко Юлія	19500
SELECT t.name AS teacher,
		SUM(price_per_lesson*times_per_week*ts.children_count*52/12) AS monthly_revenue
FROM teacher_subjects AS ts
JOIN teachers AS t ON t.id = teacher_id
JOIN subjects AS s ON s.id = subject_id
GROUP BY t.name
ORDER BY monthly_revenue DESC;


-- 6) LEFT JOIN. Питання: Кількість дітей у кожного викладача упорядкувати за збільшенням. 
--               В таблиці відображати і тих у кого 0 дітей.
--    Результат: 5 записів, перша Попко Ксенія з 0 дітей.
SELECT t.name, COALESCE(SUM(ts.children_count), 0) AS children_count  FROM teachers AS t
LEFT JOIN teacher_subjects AS ts ON t.id = teacher_id
LEFT JOIN subjects AS s ON s.id = subject_id
GROUP BY t.name
ORDER BY children_count
LIMIT 5;

-- ===== C3. Агрегати і GROUP BY =====

-- 7) Агрегати. Питання:Статистика по таблиці subjects
--    Результат: count_subject 13
--               cheapest 100
--	             most_expensive 500	
--               avg_price 250.0	
--               total 7550

SELECT COUNT(*) AS count_subject,
		MIN(price_per_lesson) AS cheapest,
        MAX(price_per_lesson) AS most_expensive,
        ROUND(AVG(price_per_lesson), 1) AS avg_price,
        SUM(price_per_lesson*times_per_week) AS total
FROM subjects;

-- 8) GROUP BY. Питання:Скількі викладачів на кожній локації
--    Результат: 3 рядки, локація - кількість викладачів 
SELECT location, COUNT(*) AS count_teacher FROM teachers
GROUP BY location;

-- 9) GROUP BY + HAVING. Питання: Які викладачі мають сумму за заняття більше 70000 за місяць
--    Результат:4 рядочка: призвіще та сумма за місяць, найбільша 156216, найменша 77566

SELECT t.name AS teacher, SUM(price_per_lesson*times_per_week*ts.children_count*52/12) AS monthly_revenue 
FROM teacher_subjects AS ts
JOIN teachers AS t ON t.id = teacher_id
JOIN subjects AS s ON s.id = subject_id
GROUP BY t.name
HAVING monthly_revenue > 70000
ORDER BY monthly_revenue DESC;

-- 10)Питання: В залежності від  місячної суми за предметами проставити рівень викладача
--    Результат: 15 рядків: викладач, сума, звання. Перший рядок:Узенченко Кристина	156216	Лідер
--               Останній рядок: Лисенко Юлія	19500	Неповна включеність
WITH teacher_revenue AS(
	SELECT t.name AS teacher, 
			SUM(s.price_per_lesson*s.times_per_week*ts.children_count*52/12) AS monthly_revenue	
	FROM teacher_subjects AS ts
	JOIN teachers AS t ON t.id = teacher_id
	JOIN subjects AS s ON s.id = subject_id
	GROUP BY t.name
	ORDER BY monthly_revenue DESC)

SELECT tr.teacher,
		tr.monthly_revenue,
		(
		SELECT tl.level
		FROM teacher_levels AS tl
		WHERE tr.monthly_revenue < tl.upper_limit
		ORDER BY tl.upper_limit
		LIMIT 1) 
		AS teacher_level

	FROM teacher_revenue AS tr
	ORDER BY tr.monthly_revenue	DESC;
