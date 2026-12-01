# SQL Developer Password Decryptor

[Read in English](README.md)

Python-скрипт для восстановления сохранённого пароля подключения Oracle SQL Developer. Скрипт проверен на Oracle SQL Developer 21.

## Установка

Установите зависимость в том же окружении Python, в котором будете запускать скрипт.

```bash
python -m pip install pycryptodome
```

## Где найти файлы

Откройте папку профиля SQL Developer. Вместо `system21.x.x.x` используйте имя папки вашей сборки.

| Система | Папка профиля |
| --- | --- |
| Windows | `%APPDATA%\SQL Developer\system21.x.x.x\` |
| macOS и Linux | `~/.sqldeveloper/system21.x.x.x/` |

Внутри папки понадобятся два файла.

| Файл | Какое значение взять |
| --- | --- |
| `o.jdeveloper.db.connection/connections.json` | Поле `password` у нужного подключения |
| `o.sqldeveloper/product-preferences.xml` | Значение настройки `db.system.id` из того же профиля |

## Запуск

1. Откройте `sqldeveloper-password-decryptor.py`.
2. Вставьте значение `db.system.id` в `db_system_id`, а значение поля `password` - в `encrypted_password`.
3. Запустите скрипт из папки проекта.

   ```bash
   python sqldeveloper-password-decryptor.py
   ```

Скрипт выводит расшифрованный пароль в терминал.

<table>
	<tr>
		<td valign="center" width="49%"><img src="https://github.com/Ruslan-Shevyrev/Ruslan-Shevyrev/blob/main/logoRS/logo_mini.gif" title="logo"></td>
		<td valign="center" width="49%"><img src="https://github.com/Ruslan-Shevyrev/Ruslan-Shevyrev/blob/main/logoRS/logoRS_FULL.png" title="RuslanShevyrev"></td>
	</tr>
</table>
