#!/usr/bin/env python3
import codecs, os, select, sys, termios, tty
if len(sys.argv) != 2:
    print("Использование: python3 usb-terminal.py /dev/ttyACM0")
    sys.exit(1)
fd = None
try:
    fd = os.open(sys.argv[1], os.O_RDWR | os.O_NOCTTY | os.O_NONBLOCK)
    tty.setraw(fd)
    decoder = codecs.getincrementaldecoder("utf-8")(errors="replace")
    print("Введите пример и нажмите Enter. Для выхода нажмите Ctrl+C.", flush=True)
    while True:
        ready, _, _ = select.select([fd, sys.stdin], [], [])
        if fd in ready:
            data = os.read(fd, 1024)
            if not data: break
            sys.stdout.write(decoder.decode(data))
            sys.stdout.flush()
        if sys.stdin in ready:
            line = sys.stdin.readline()
            if not line: break
            os.write(fd, line.rstrip("\r\n").encode("utf-8") + b"\r\n")
except (OSError, KeyboardInterrupt) as exc:
    print("\nСоединение завершено:", exc)
finally:
    if fd is not None:
        os.close(fd)
