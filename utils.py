import csv
import sys
import termios
import tty

def load_csv_dict(filepath):
    rows = []
    with open(filepath, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            rows.append(row)
    return rows

def save_csv_dict(filepath, data, fieldnames):
    with open(filepath, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

def convert_numeric_fields(rows, numeric_fields):
    for row in rows:
        for field_name, convert_func in numeric_fields.items():
            if field_name in row:
                try:
                    row[field_name] = convert_func(row[field_name])
                except (ValueError, TypeError):
                    pass

def filter_list(list, filter_by, criterion):
    new_list = []
    for i in list:
        if i[filter_by].lower() == criterion.lower():
            new_list.append(i)
    return new_list

def get_key():
  """Capture a single keypress, including arrow keys."""
  fd = sys.stdin.fileno()
  old_settings = termios.tcgetattr(fd)
  try:
    tty.setraw(sys.stdin.fileno())
    ch = sys.stdin.read(1)
    # Arrow keys send escape sequences: \x1b[A (up), \x1b[B (down), etc.
    if ch == '\x1b':  # ESC character
      ch = sys.stdin.read(1)
      if ch == '[':  # CSI (Control Sequence Introducer)
        ch = sys.stdin.read(1)
        if ch == 'A':
          return 'up'
        elif ch == 'B':
          return 'down'
        elif ch == 'C':
          return 'right'
        elif ch == 'D':
          return 'left'
    elif ch == '\r' or ch == '\n':
      return 'enter'
    elif ch == '\x7f' or ch == '\x08':  # Backspace/Delete
      return 'delete'
    elif ch == '\x03':  # Ctrl+C
      return 'exit'
    else:
      return ch
  finally:
    termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

def serialize_list(items):
    name_list = []
    if len(items) == 0:
       return ""
    else:
      for item in items:
        if isinstance(item, dict):
            name_list.append(item["name"])
    final_list = "|".join(name_list)
    return final_list

def deserialize_list(text):
    if len(text) == 0:
       return []
    split_list = text.split("|")
    return split_list

def clear_screen():
  """Clear the terminal screen."""
  print("\033[2J\033[H", end="")
