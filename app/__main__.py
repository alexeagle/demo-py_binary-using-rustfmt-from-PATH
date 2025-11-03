import argparse
import json
import os
import subprocess
import sys

parser = argparse.ArgumentParser()
parser.add_argument("message", help="Message to print from the Rust snippet")
parser.add_argument("--output", required=True, help="Path where the Rust snippet should be written")
args = parser.parse_args()
message = args.message
escaped_message = json.dumps(message)

# the following formats a small Rust snippet
unformatted_rust = f"fn main(){{println!({escaped_message});}}"
try:
    formatted = subprocess.run(
        ["rustfmt", "--emit", "stdout"],
        input=unformatted_rust,
        text=True,
        capture_output=True,
        check=True,
    ).stdout
except (subprocess.CalledProcessError, FileNotFoundError):
    print(f"PATH during rustfmt invocation: {os.environ.get('PATH', '')}", file=sys.stderr)
    raise

output_path = args.output
os.makedirs(os.path.dirname(output_path), exist_ok=True)
with open(output_path, "w", encoding="utf-8") as output_file:
    output_file.write(formatted)
