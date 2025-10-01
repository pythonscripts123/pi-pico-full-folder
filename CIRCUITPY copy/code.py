# Safe Pi Pico HID example — opens Notepad and types a message
import time
import usb_hid
import board
import digitalio
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode

# --- LED blink for debug ---
led = digitalio.DigitalInOut(board.LED)
led.direction = digitalio.Direction.OUTPUT

def blink(times=2, delay=0.12):
for _ in range(times):
led.value = True
time.sleep(delay)
led.value = False
time.sleep(delay)

blink(2)

# --- Setup keyboard HID ---
kbd = Keyboard(usb_hid.devices)
time.sleep(2) # allow host to enumerate the device

# Helper to send a key or (modifier, key)
def send_key(key):
if isinstance(key, (list, tuple)):
kbd.send(*key)
else:
kbd.send(key)

# Character mapping for many printable characters (US layout assumed)
CHAR_MAP = {
' ': Keycode.SPACE,
'!': (Keycode.SHIFT, Keycode.ONE),
'"': (Keycode.SHIFT, Keycode.QUOTE),
'#': (Keycode.SHIFT, Keycode.THREE),
'$': (Keycode.SHIFT, Keycode.FOUR),
'%': (Keycode.SHIFT, Keycode.FIVE),
'&': (Keycode.SHIFT, Keycode.SEVEN),
"'": Keycode.QUOTE,
'(': (Keycode.SHIFT, Keycode.NINE),
')': (Keycode.SHIFT, Keycode.ZERO),
'*': (Keycode.SHIFT, Keycode.EIGHT),
'+': (Keycode.SHIFT, Keycode.EQUALS),
',': Keycode.COMMA,
'-': Keycode.MINUS,
'.': Keycode.PERIOD,
'/': Keycode.SLASH,
':': (Keycode.SHIFT, Keycode.SEMICOLON),
';': Keycode.SEMICOLON,
'<': (Keycode.SHIFT, Keycode.COMMA),
'=': Keycode.EQUALS,
'>': (Keycode.SHIFT, Keycode.PERIOD),
'?': (Keycode.SHIFT, Keycode.SLASH),
'@': (Keycode.SHIFT, Keycode.TWO),
'[': Keycode.LEFT_BRACKET,
'\\': Keycode.BACKSLASH,
']': Keycode.RIGHT_BRACKET,
'^': (Keycode.SHIFT, Keycode.SIX),
'_': (Keycode.SHIFT, Keycode.MINUS),
'`': Keycode.BACKQUOTE,
'{': (Keycode.SHIFT, Keycode.LEFT_BRACKET),
'|': (Keycode.SHIFT, Keycode.BACKSLASH),
'}': (Keycode.SHIFT, Keycode.RIGHT_BRACKET),
'~': (Keycode.SHIFT, Keycode.BACKQUOTE),
# Add extra mappings here if you need them
}

# Add digits to the CHAR_MAP programmatically
digit_names = ["ZERO","ONE","TWO","THREE","FOUR","FIVE","SIX","SEVEN","EIGHT","NINE"]
for ch, name in zip("0123456789", digit_names):
CHAR_MAP[ch] = getattr(Keycode, name)

# Type text robustly (handles letters, digits, mapped punctuation)
def type_text(text, delay_between_keys=0.06):
for ch in text:
# letters
if ch.isalpha():
key = getattr(Keycode, ch.upper())
if ch.isupper():
send_key((Keycode.SHIFT, key))
else:
send_key(key)
# mapped characters (digits & punctuation)
elif ch in CHAR_MAP:
send_key(CHAR_MAP[ch])
# newline
elif ch == '\n':
kbd.send(Keycode.ENTER)
else:
# unknown char: skip and blink LED once to indicate skip
blink(1, 0.07)
time.sleep(delay_between_keys)

# --- Open Run dialog (Win+R) and launch Notepad ---
kbd.send(Keycode.WINDOWS, Keycode.R)
time.sleep(0.6)
type_text("notepad", delay_between_keys=0.08)
kbd.send(Keycode.ENTER)
time.sleep(0.9) # wait for Notepad to appear

# --- Message to type (edit this to whatever harmless text you want) ---
message = 'Write-Output "Hello, world!"\nThis is a harmless test from Raspberry Pi Pico.\n1234567890 ~!@#$%^&*()_+-=[]\\{}|;:\'",.<>/?'
type_text(message, delay_between_keys=0.05)

# Final blink to show completion
blink(4)