#!/usr/bin/env python3
"""Entry generator: Resolution I Already Broke (one funny line).

Behaviour contract:
- The entry text is a single fixed line, 102 characters, under the
  field's 160-character cap.
- Running this module writes that line plus one trailing newline to
  ``entry.txt`` inside the directory named by the ``OUTPUT_DIR``
  environment variable, falling back to ``/output`` when unset.
- The output directory is created if missing; the file is left with
  mode 0644 regardless of the caller's umask; nothing is ever written
  inside the repository itself, so the program works from a read-only
  checkout under an unprivileged user.
- Standard library only; exit status 0 on success.
"""

import os
import sys

# The joke turns on itself: the research meant to save the resolution
# is exactly what breaks it, and "two hours" prices the damage.
ENTRY_LINE = (
    "My resolution was less screen time, which I broke by googling "
    "how to reduce screen time for two hours."
)

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
OUTPUT_MODE = 0o644


def resolve_output_dir(environ=None):
    """Return the directory the entry file belongs in.

    An explicit ``OUTPUT_DIR`` wins; an empty value is treated the
    same as unset so a stray export cannot redirect output into the
    current working directory.
    """
    environ = os.environ if environ is None else environ
    chosen = environ.get("OUTPUT_DIR", "").strip()
    return chosen or DEFAULT_OUTPUT_DIR


def render_entry():
    """Return the exact bytes of the entry file: line + newline."""
    return (ENTRY_LINE + "\n").encode("utf-8")


def write_entry(output_dir):
    """Create ``output_dir`` if needed and write the entry file.

    Returns the path written. The mode is forced after writing so a
    restrictive umask cannot leave the result unreadable to whoever
    collects it.
    """
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(destination, "wb") as handle:
        handle.write(render_entry())
    os.chmod(destination, OUTPUT_MODE)
    return destination


def main(argv=None):
    """Write the entry and report success; arguments are ignored."""
    del argv  # The field takes no parameters; the line is fixed.
    write_entry(resolve_output_dir())
    return 0


if __name__ == "__main__":
    sys.exit(main())
