# Безопасные ad-hoc команды

```bash
ansible linux_servers -i inventory.ini -m ansible.builtin.ping
ansible linux_servers -i inventory.ini -m ansible.builtin.setup -a "filter=ansible_distribution*"
ansible linux_servers -i inventory.ini -m ansible.builtin.command -a "id"
ansible linux_servers -i inventory.ini -m ansible.builtin.command -a "systemctl is-active ssh"
ansible linux_servers -i inventory.ini -b -m ansible.builtin.command -a "sshd -T"
```

Не помещайте конвейеры `|`, перенаправления и `sudo` внутрь аргумента модуля `command`. Для повышения прав используйте `-b`.
