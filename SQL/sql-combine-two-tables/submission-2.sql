SELECT
    first_name,
    last_name,
    address.city AS city,
    address.state AS state
FROM person
LEFT JOIN address ON person.person_id = address.person_id