# План ad-hoc проверки

| Проверка | Модуль | Команда/аргумент | Меняет систему? |
|---|---|---|---|
| Доступность | `ansible.builtin.ping` | — | Нет |
| Версия ОС | `ansible.builtin.setup` | `filter=ansible_distribution*` | Нет |
| Текущий пользователь | `ansible.builtin.command` | `id` | Нет |
| Состояние SSH | `ansible.builtin.command` | `systemctl is-active ssh` | Нет |
| Эффективная конфигурация SSH | `ansible.builtin.command` + `-b` | `sshd -T` | Нет |
