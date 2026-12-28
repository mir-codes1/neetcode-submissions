SELECT name, COALESCE(SUM(distance), 0) AS travelled_distance
FROM users
LEFT JOIN rides on users.id = rides.user_id
GROUP BY users.id
ORDER BY travelled_distance DESC, name ASC;