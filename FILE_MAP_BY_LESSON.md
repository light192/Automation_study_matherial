# Карта файлов по занятиям

Все пути указаны от корня репозитория.

## Занятие 1

| Назначение | Путь | Как использовать |
|---|---|---|
| Основной | `student/data/logs/lesson_01/auth_manual_demo.log` | Разберите события вручную и сравните вывод с вопросами занятия. |

## Занятие 2

| Назначение | Путь | Как использовать |
|---|---|---|
| Стартовый проект | `student/starter_projects/lesson_02/automation_project/` | Скопируйте папку целиком и продолжайте работу в ней. |
| Исходный лог | `student/data/logs/lesson_02/auth_project_seed.log` | Используется как `automation_project/data/auth.log`. |

## Занятие 3

| Назначение | Путь | Как использовать |
|---|---|---|
| Шаблон | `student/templates/lesson_03/automation_task_map.md` | Заполните карту пяти задач автоматизации. |
| Лог для ручного разбора | `student/data/logs/lesson_01/auth_manual_demo.log` | Используйте для проверки выбранного сценария. |

## Занятие 4

| Назначение | Путь | Как использовать |
|---|---|---|
| Лог | `student/data/logs/lesson_01/auth_manual_demo.log` | Определите поля события. |
| CSV | `student/data/csv/failed_logins_clean.csv` | Сравните табличный формат с логом. |
| JSON | `student/data/json/events_array.json` | Найдите ключи, значения и объекты. |
| YAML | `student/data/yaml/lesson_04/event_example.yml` | Проверьте влияние отступов. |
| Конфигурация | `student/data/configs/sshd_config_weak.conf` | Выделите параметры и ИБ-риски. |

## Занятие 5

| Назначение | Путь | Как использовать |
|---|---|---|
| Исходный лог | `student/data/logs/lesson_05/auth_reading_training.log` | Скопируйте как `automation_project/data/auth.log`. |
| Заготовка | `student/python/lesson_05/read_file_skeleton.py` | Скопируйте в `automation_project/src/main.py` и дополните. |

## Занятие 6

| Назначение | Путь | Как использовать |
|---|---|---|
| Исходный лог | `student/data/logs/lesson_06/auth_filter_training.log` | Скопируйте как `automation_project/data/auth.log`. |
| Заготовка | `student/python/lesson_06/filter_failed_skeleton.py` | Дополните фильтрацию и сохранение результата. |
| Самопроверка | `student/expected/EXPECTED_METRICS.md` | Сравните число найденных строк. |

## Занятие 7

| Назначение | Путь | Как использовать |
|---|---|---|
| Примеры строк | `student/data/logs/lesson_07/regex_examples.txt` | Проверяйте шаблон на каждой строке отдельно. |
| Расширенный лог | `student/data/logs/lesson_08/auth_regex_training.log` | Используйте после разбора примеров. |

## Занятие 8

| Назначение | Путь | Как использовать |
|---|---|---|
| Исходный лог | `student/data/logs/lesson_08/auth_regex_training.log` | Скопируйте как `automation_project/data/auth.log`. |
| Заготовка | `student/python/lesson_08/regex_report_skeleton.py` | Дополните проверку IP и CSV-отчет. |
| Самопроверка | `student/expected/EXPECTED_METRICS.md` | Проверьте число корректно разобранных событий. |

## Занятие 9

| Назначение | Путь | Как использовать |
|---|---|---|
| Пограничные случаи | `student/data/logs/lesson_09/auth_regex_edge_cases.log` | Проверьте `invalid user`, IPv6 и поврежденные строки. |
| Журнал тестирования | `student/templates/lesson_09/regex_test_log.md` | Фиксируйте ожидание, результат и исправление. |
| Контрольная точка | `student/checkpoints/checkpoint_after_lesson_09.zip` | Используйте только для восстановления проекта. |

## Занятие 10

| Назначение | Путь | Как использовать |
|---|---|---|
| JSON-модель | `student/data/json/events_array.json` | Изучите список объектов и поля события. |
| Вложенный JSON | `student/data/json/events_nested.json` | Сравните плоскую и вложенную структуру. |

## Занятие 11

| Назначение | Путь | Как использовать |
|---|---|---|
| Исходный лог | `student/data/logs/lesson_11/auth_counting_training.log` | Скопируйте как `automation_project/data/auth.log`. |
| Самопроверка | `student/expected/EXPECTED_METRICS.md` | Сравните TOP IP и количество событий. |

## Занятие 12

| Назначение | Путь | Как использовать |
|---|---|---|
| Исходный лог | `student/data/logs/lesson_12/auth_reporting_training.log` | Скопируйте как `automation_project/data/auth.log`. |
| Образец CSV | `student/data/csv/failed_logins_clean.csv` | Сравните заголовки и типы значений. |
| Образец JSON | `student/data/json/events_array.json` | Сравните структуру с собственным отчетом. |
| CSV-риски | `student/data/csv/csv_formula_injection_demo.csv` | Не открывайте без анализа; обсудите защиту от формул. |

## Занятие 13

| Назначение | Путь | Как использовать |
|---|---|---|
| Проблемные файлы | `student/data/errors/lesson_13_14/` | Изучите сценарии: пустой файл, шум, повреждение, кодировка и отсутствующий путь. |
| Инструкция | `student/data/errors/lesson_13_14/README.md` | Выполняйте сценарии по порядку. |

## Занятие 14

| Назначение | Путь | Как использовать |
|---|---|---|
| Набор ошибок | `student/data/errors/lesson_13_14/` | Запустите скрипт на каждом входном файле. |
| Метрики рабочего лога | `student/expected/EXPECTED_METRICS.md` | После исправлений снова проверьте нормальный файл. |

## Занятие 15

| Назначение | Путь | Как использовать |
|---|---|---|
| Чек-лист ревью | `student/templates/lesson_15/code_review_checklist.md` | Проверьте код и README. |
| Контрольная точка | `student/checkpoints/checkpoint_after_lesson_15.zip` | Используйте только для восстановления проекта. |

## Занятие 16

| Назначение | Путь | Как использовать |
|---|---|---|
| Три входных файла | `student/data/logs/lesson_17/` | Спроектируйте параметры `--input`, `--csv`, `--json`, `--log`, `--top`. |
| Метрики | `student/expected/EXPECTED_METRICS.md` | Определите, какие данные должен фиксировать logging. |

## Занятие 17

| Назначение | Путь | Как использовать |
|---|---|---|
| Данные дня 1 | `student/data/logs/lesson_17/auth_cli_day1.log` | Первый CLI-запуск. |
| Данные дня 2 | `student/data/logs/lesson_17/auth_cli_day2.log` | Повторный запуск без изменения кода. |
| Данные дня 3 | `student/data/logs/lesson_17/auth_cli_day3.log` | Проверьте другое распределение событий. |

## Занятие 18

| Назначение | Путь | Как использовать |
|---|---|---|
| Примеры prompt | `student/templates/lesson_18/safe_prompt_examples.md` | Сравните безопасный и небезопасный запрос. |
| Данные для обезличенного примера | `student/data/logs/lesson_07/regex_examples.txt` | Передавайте ИИ только учебные строки без секретов. |

## Занятие 19

| Назначение | Путь | Как использовать |
|---|---|---|
| Проблемный черновик | `student/python/lesson_19/ai_draft_with_errors.py` | Не запускайте до ручной проверки. |
| Контрольный лог | `student/data/logs/lesson_19/auth_ai_check.log` | Используйте после исправления. |
| Шаблон отчета | `student/templates/lesson_20/ai_check_report_template.md` | Зафиксируйте найденные ошибки и доказательства. |

## Занятие 20

| Назначение | Путь | Как использовать |
|---|---|---|
| Журнал ИИ | `student/templates/lesson_20/ai_log_template.md` | Скопируйте как `automation_project/notes/ai_log.md`. |
| AI-check | `student/templates/lesson_20/ai_check_report_template.md` | Скопируйте как `automation_project/notes/ai_check_report.md`. |
| Контрольная точка | `student/checkpoints/checkpoint_after_lesson_20.zip` | Используйте только для восстановления. |

## Занятие 21

| Назначение | Путь | Как использовать |
|---|---|---|
| Описание стенда | `student/ansible/lesson_21/stand_description.md` | Сопоставьте роли control node и managed host. |
| Проверка среды | `student/tools/preflight_lab.py` | Запустите из корня проекта. |

## Занятие 22

| Назначение | Путь | Как использовать |
|---|---|---|
| Inventory-шаблон | `student/ansible/lesson_22/inventory_template.ini` | Скопируйте как `automation_project/ansible/inventory.ini` и исправьте адрес. |
| Ошибочный host | `student/ansible/lesson_22/inventory_wrong_host.ini` | Используйте для диагностики `UNREACHABLE`. |
| Ошибочный user | `student/ansible/lesson_22/inventory_wrong_user.ini` | Используйте для диагностики `Permission denied`. |

## Занятие 23

| Назначение | Путь | Как использовать |
|---|---|---|
| YAML корректный | `student/data/yaml/lesson_23/yaml_valid.yml` | Разберите структуру. |
| YAML с ошибкой | `student/data/yaml/lesson_23/yaml_bad_indent.yml` | Найдите и исправьте отступы. |
| Ad-hoc справочник | `student/ansible/lesson_23/ad_hoc_commands.md` | Используйте точные безопасные команды. |

## Занятие 24

| Назначение | Путь | Как использовать |
|---|---|---|
| План проверки | `student/ansible/lesson_24/ad_hoc_check_plan.md` | Выполните команды на учебном managed host. |
| Конфигурации для сравнения | `student/data/configs/` | Сопоставьте фактический вывод со слабыми и безопасными примерами. |

## Занятие 25

| Назначение | Путь | Как использовать |
|---|---|---|
| Шаблон отчета | `student/templates/lesson_25/server_check_report_template.md` | Скопируйте в `automation_project/ansible/server_check_report.md`. |
| Контрольная точка | `student/checkpoints/checkpoint_after_lesson_25.zip` | Используйте только для восстановления проекта. |

## Занятие 26

| Назначение | Путь | Как использовать |
|---|---|---|
| Анатомия playbook | `student/ansible/lesson_26/playbook_anatomy.yml` | Подпишите назначение каждого элемента. |

## Занятие 27

| Назначение | Путь | Как использовать |
|---|---|---|
| Заготовка playbook | `student/ansible/lesson_27/01_packages_services_skeleton.yml` | Скопируйте в `automation_project/ansible/playbooks/01_packages_services.yml`. |
| Inventory | `student/ansible/lesson_22/inventory_template.ini` | Исправьте под свой стенд. |

## Занятие 28

| Назначение | Путь | Как использовать |
|---|---|---|
| Заготовка playbook | `student/ansible/lesson_28/02_users_ssh_skeleton.yml` | Дополните безопасную настройку пользователя и SSH. |
| Восстановление | `student/ansible/lesson_28/ssh_recovery.md` | Прочитайте до первого запуска. |
| Конфигурации | `student/data/configs/sshd_config_secure.conf` | Используйте как ориентир, а не как файл для слепого копирования. |

## Занятие 29

| Назначение | Путь | Как использовать |
|---|---|---|
| Неидемпотентный пример | `student/ansible/lesson_29/not_idempotent.yml` | Объясните, почему каждый запуск меняет файл. |
| Идемпотентный пример | `student/ansible/lesson_29/idempotent.yml` | Сравните с предыдущим вариантом. |

## Занятие 30

| Назначение | Путь | Как использовать |
|---|---|---|
| Шаблон Jinja2 | `student/ansible/lesson_30/pm5_sshd_hardening.conf.j2` | Скопируйте в `automation_project/ansible/templates/`. |
| Заготовка playbook | `student/ansible/lesson_30/03_template_handler_skeleton.yml` | Дополните `template`, `validate` и handler. |

## Занятие 31

| Назначение | Путь | Как использовать |
|---|---|---|
| Шаблон отчета | `student/templates/lesson_31/idempotence_check_template.md` | Скопируйте в `automation_project/ansible/reports/idempotence_check.md`. |
| Контрольная точка | `student/checkpoints/checkpoint_after_lesson_31.zip` | Используйте только для восстановления проекта. |

## Занятие 32

| Назначение | Путь | Как использовать |
|---|---|---|
| Классификация данных | `student/ansible/lesson_32/secret_classification.csv` | Определите, что запрещено хранить открыто и отправлять в ИИ. |
| Примеры prompt | `student/templates/lesson_18/safe_prompt_examples.md` | Повторите правила обезличивания. |

## Занятие 33

| Назначение | Путь | Как использовать |
|---|---|---|
| Открытые переменные | `student/ansible/lesson_33/vars.yml` | Скопируйте в `group_vars/linux_servers/vars.yml`. |
| Шаблон Vault | `student/ansible/lesson_33/vault.yml.example` | Не переименовывайте в рабочий Vault без шифрования. |
| Playbook | `student/ansible/lesson_33/04_secure_variables.yml` | Проверьте `no_log` и отсутствие вывода секрета. |

## Занятие 34

| Назначение | Путь | Как использовать |
|---|---|---|
| Небезопасный ИИ-черновик | `student/ansible/lesson_34/ai_draft_unsafe.yml` | Не запускайте. Сначала выполните ручной AI-check. |
| Шаблон проверки | `student/templates/lesson_34/ai_check_ansible_template.md` | Зафиксируйте каждую проблему и исправление. |

## Занятие 35

| Назначение | Путь | Как использовать |
|---|---|---|
| Финальный лог | `student/data/logs/lesson_35/auth_final_project.log` | Используйте для итогового запуска Python-скрипта. |
| Чек-лист проекта | `student/templates/lesson_35/final_project_checklist.md` | Проверьте все артефакты до защиты. |
| Метрики | `student/expected/EXPECTED_METRICS.md` | Сравните итоговый результат с эталоном. |

## Занятие 36

| Назначение | Путь | Как использовать |
|---|---|---|
| Сценарий защиты | `student/templates/lesson_36/defense_scenario_template.md` | Подготовьте демонстрацию без лишних действий. |
| Рефлексия | `student/templates/lesson_36/reflection_template.md` | Заполните после защиты. |
