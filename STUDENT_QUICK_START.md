# Быстрый старт студента

## 1. Получите комплект

Скачайте ZIP с GitHub или клонируйте репозиторий.

```bash
git clone <REPOSITORY_URL>
cd <REPOSITORY_FOLDER>
```

## 2. Создайте рабочий проект

Скопируйте папку:

```text
student/starter_projects/lesson_02/automation_project/
```

в свою рабочую папку. Все дальнейшие задания выполняются внутри этой копии.

## 3. Копируйте входные данные, а не редактируйте оригинал

Пример для занятия 6:

```bash
cp student/data/logs/lesson_06/auth_filter_training.log automation_project/data/auth.log
```

В PowerShell:

```powershell
Copy-Item student/data/logs/lesson_06/auth_filter_training.log automation_project/data/auth.log
```

## 4. Проверьте результат

Откройте `student/expected/EXPECTED_METRICS.md`. Сравнивайте только метрики, а не готовый код.

## 5. Восстановление

Контрольные точки находятся в `student/checkpoints/`. Используйте их после пропуска занятия или если проект невозможно восстановить за разумное время. Не подменяйте ими собственную работу без необходимости.
