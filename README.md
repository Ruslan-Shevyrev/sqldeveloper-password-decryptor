# SQL Developer Password Decryptor

[Читать на русском](README.ru.md)

A Python script for recovering a saved Oracle SQL Developer connection password. The script was tested with Oracle SQL Developer 21.

## Installation

Install the dependency in the same Python environment you will use to run the script.

```bash
python -m pip install pycryptodome
```

## Where to find the files

Open the SQL Developer profile folder. Replace `system21.x.x.x` with the folder name for your build.

| Operating system | Profile folder |
| --- | --- |
| Windows | `%APPDATA%\SQL Developer\system21.x.x.x\` |
| macOS and Linux | `~/.sqldeveloper/system21.x.x.x/` |

Find these two files inside the profile folder.

| File | Value to copy |
| --- | --- |
| `o.jdeveloper.db.connection/connections.json` | The `password` field for the connection you want |
| `o.sqldeveloper/product-preferences.xml` | The `db.system.id` setting from the same profile |

## Usage

1. Open `sqldeveloper-password-decryptor.py`.
2. Assign the `db.system.id` value to `db_system_id` and the `password` value to `encrypted_password`.
3. Run the script from the project folder.

   ```bash
   python sqldeveloper-password-decryptor.py
   ```

The script prints the decrypted password to the terminal.

<table>
	<tr>
		<td valign="center" width="49%"><img src="https://github.com/Ruslan-Shevyrev/Ruslan-Shevyrev/blob/main/logoRS/logo_mini.gif" title="logo"></td>
		<td valign="center" width="49%"><img src="https://github.com/Ruslan-Shevyrev/Ruslan-Shevyrev/blob/main/logoRS/logoRS_FULL.png" title="RuslanShevyrev"></td>
	</tr>
</table>
