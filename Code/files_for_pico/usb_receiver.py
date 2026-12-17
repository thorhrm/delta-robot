"""Receive newline-terminated x,y coordinates over the Pico's USB serial."""

import select
import sys


_poll = select.poll()
_poll.register(sys.stdin, select.POLLIN)
_buffer = ""


def receive_coordinates():
    """Return (x, y) when a complete message arrives, otherwise None."""
    global _buffer

    while _poll.poll(0):
        char = sys.stdin.read(1)
        
        if not char:
            break

        if char == "\n":
            message = _buffer.strip()
            _buffer = ""

            try:
                x_text, y_text = message.split(",")
                return float(x_text), float(y_text)
            except ValueError:
                continue

        elif char != "\r":
            _buffer += char

            if len(_buffer) > 50:
                _buffer = ""

    return None
