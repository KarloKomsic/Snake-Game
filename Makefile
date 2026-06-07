PREFIX ?= /usr/local
BINDIR ?= $(DESTDIR)$(PREFIX)/bin
LIBDIR ?= $(DESTDIR)$(PREFIX)/lib/snake-game
APPDIR ?= $(DESTDIR)$(PREFIX)/share/applications
ICONDIR ?= $(DESTDIR)$(PREFIX)/share/icons/hicolor

.PHONY: build install uninstall clean

build:
	pyinstaller Snake.spec

install: build
	install -d $(LIBDIR)
	cp -r dist/Snake/* $(LIBDIR)/
	install -d $(BINDIR)
	ln -sf $(LIBDIR)/Snake $(BINDIR)/snake
	install -d $(APPDIR)
	install -m 644 snake.desktop $(APPDIR)
	for size in 16 32 48 64 128 256; do \
		install -d $(ICONDIR)/$${size}x$${size}/apps; \
		install -m 644 assets/icons/$${size}.png $(ICONDIR)/$${size}x$${size}/apps/snake.png; \
	done
	@echo "Installed. Run 'snake' to start, or find Snake Game in your app launcher."

uninstall:
	rm -rf $(LIBDIR)
	rm -f $(BINDIR)/snake
	rm -f $(APPDIR)/snake.desktop
	for size in 16 32 48 64 128 256; do \
		rm -f $(ICONDIR)/$${size}x$${size}/apps/snake.png; \
	done
	@echo "Uninstalled."

clean:
	rm -rf build dist
