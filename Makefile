read-dialogs:
	python telegram/mark_dialogs_as_readed.py

package-yandex:
	rm -rf telegram_read_dialogs.zip
	rm -rf telegram_read_dialogs
	mkdir -p telegram_read_dialogs/telegram
	cp -r lamda/yandex/handler_read_dialog.py telegram_read_dialogs
	cp -r telegram/read_dialogs.py telegram_read_dialogs/telegram
	cp -r telegram/settings.py telegram_read_dialogs/telegram
	cp -r telegram/__init__.py telegram_read_dialogs/telegram
	cp -r requirements.txt telegram_read_dialogs
	cd telegram_read_dialogs && zip -r ../telegram_read_dialogs.zip .
	rm -rf telegram_read_dialogs