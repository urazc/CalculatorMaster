#!/usr/bin/env python3
"""A local browser interface for the Calculator Master operations.

Run with Python 3.9 or newer. No additional packages are required.
The server listens on the local computer only, and is stopped with Ctrl+C.
"""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from importlib import import_module, util
from pathlib import Path
import json
import math
import re
import sys
import threading
import webbrowser

BASE_DIR = Path(__file__).resolve().parent
ASSETS = BASE_DIR / "calculator_gui"


def field(label, integer=False):
    return {"label": label, "integer": integer}


N = field("Number")
A_B = [field("First number"), field("Second number")]
R = field("Radius")
H = field("Height")

# The final two fields identify the existing student module and function.
# Keeping this mapping in one place makes new operations easy to add.
OPERATIONS = [
    {"id": "add", "group": "Basics", "name": "Addition", "summary": "Add two numbers together.", "fields": A_B, "module": "add", "function": "add"},
    {"id": "subtract", "group": "Basics", "name": "Subtraction", "summary": "Take the second number away from the first.", "fields": A_B, "module": "subtract", "function": "subtract"},
    {"id": "multiply", "group": "Basics", "name": "Multiplication", "summary": "Multiply two numbers together.", "fields": A_B, "module": "multiply", "function": "multiply"},
    {"id": "divide", "group": "Basics", "name": "Division", "summary": "Divide the first number by the second.", "fields": A_B, "module": "divide", "function": "divide"},
    {"id": "floor_divide", "group": "Basics", "name": "Floor division", "summary": "Divide and round down to the nearest whole number.", "fields": A_B, "module": "floor_divide", "function": "floor_divide"},
    {"id": "modulo", "group": "Basics", "name": "Remainder", "summary": "Find the remainder after division. Use a non-negative first number and a positive second number.", "fields": A_B, "module": "modulo", "function": "modulo"},
    {"id": "percentage", "group": "Basics", "name": "Percentage", "summary": "Find what percentage the part is of the whole.", "fields": [field("Part"), field("Whole")], "module": "percentage", "function": "percentage"},
    {"id": "average", "group": "Basics", "name": "Average", "summary": "Find the mean of two numbers.", "fields": A_B, "module": "average", "function": "average"},
    {"id": "absolute", "group": "Basics", "name": "Absolute value", "summary": "Find a number’s distance from zero.", "fields": [N], "module": "absolute", "function": "absolute"},
    {"id": "square", "group": "Scientific", "name": "Square", "summary": "Multiply a number by itself.", "fields": [N], "module": "square", "function": "square"},
    {"id": "cube", "group": "Scientific", "name": "Cube", "summary": "Multiply a number by itself three times.", "fields": [N], "module": "cube", "function": "cube"},
    {"id": "power", "group": "Scientific", "name": "Power", "summary": "Raise a base to an exponent.", "fields": [field("Base"), field("Exponent")], "module": "power", "function": "power"},
    {"id": "square_root", "group": "Scientific", "name": "Square root", "summary": "Find the square root of a non-negative number.", "fields": [N], "module": "square_root", "function": "square_root"},
    {"id": "cube_root", "group": "Scientific", "name": "Cube root", "summary": "Find the cube root of a number.", "fields": [N], "module": "cube_root", "function": "cube_root"},
    {"id": "nth_root", "group": "Scientific", "name": "Nth root", "summary": "Find a root using a positive whole-number degree.", "fields": [field("Number"), field("Root degree", True)], "module": "nth_root", "function": "nth_root"},
    {"id": "natural_log", "group": "Scientific", "name": "Natural logarithm", "summary": "Find the natural logarithm of a positive number.", "fields": [N], "module": "natural_log", "function": "natural_log"},
    {"id": "log_base_10", "group": "Scientific", "name": "Logarithm, base 10", "summary": "Find the base-10 logarithm of a positive number.", "fields": [N], "module": "log_base_10", "function": "log_base_10"},
    {"id": "sine", "group": "Scientific", "name": "Sine", "summary": "Find the sine of an angle in radians.", "fields": [field("Angle in radians")], "module": "sine", "function": "sine"},
    {"id": "cosine", "group": "Scientific", "name": "Cosine", "summary": "Find the cosine of an angle in radians.", "fields": [field("Angle in radians")], "module": "cosine", "function": "cosine"},
    {"id": "tangent", "group": "Scientific", "name": "Tangent", "summary": "Find the tangent of an angle in radians.", "fields": [field("Angle in radians")], "module": "tangent", "function": "tangent"},
    {"id": "arcsine", "group": "Scientific", "name": "Inverse sine", "summary": "The result is an angle in radians.", "fields": [N], "module": "arcsine", "function": "arcsine"},
    {"id": "arccosine", "group": "Scientific", "name": "Inverse cosine", "summary": "The result is an angle in radians.", "fields": [N], "module": "arccosine", "function": "arccosine"},
    {"id": "arctangent", "group": "Scientific", "name": "Inverse tangent", "summary": "The result is an angle in radians.", "fields": [N], "module": "arctangent", "function": "arctangent"},
    {"id": "degrees_to_radians", "group": "Scientific", "name": "Degrees to radians", "summary": "Convert an angle from degrees to radians.", "fields": [field("Angle in degrees")], "module": "degrees_to_radians", "function": "degrees_to_radians"},
    {"id": "radians_to_degrees", "group": "Scientific", "name": "Radians to degrees", "summary": "Convert an angle from radians to degrees.", "fields": [field("Angle in radians")], "module": "radians_to_degrees", "function": "radians_to_degrees"},
    {"id": "circle_area", "group": "Geometry", "name": "Circle area", "summary": "Find the area of a circle.", "fields": [R], "module": "circle_area", "function": "circle_area"},
    {"id": "circle_perimeter", "group": "Geometry", "name": "Circle perimeter", "summary": "Find the circumference of a circle.", "fields": [R], "module": "circle_perimeter", "function": "circle_perimeter"},
    {"id": "rectangle_area", "group": "Geometry", "name": "Rectangle area", "summary": "Find the area of a rectangle.", "fields": [field("Width"), field("Height")], "module": "rectangle_area", "function": "rectangle_area"},
    {"id": "rectangle_perimeter", "group": "Geometry", "name": "Rectangle perimeter", "summary": "Find the perimeter of a rectangle.", "fields": [field("Width"), field("Height")], "module": "Rectangle-perimeter", "function": "Rectangle_perimeter"},
    {"id": "triangle_area", "group": "Geometry", "name": "Triangle area", "summary": "Find the area from the base and height.", "fields": [field("Base"), H], "module": "triangle_area", "function": "triangle_area"},
    {"id": "hypotenuse", "group": "Geometry", "name": "Hypotenuse", "summary": "Find the longest side of a right-angled triangle.", "fields": [field("First side"), field("Second side")], "module": "hypotenuse", "function": "hypotenuse"},
    {"id": "cylinder_volume", "group": "Geometry", "name": "Cylinder volume", "summary": "Find the volume of a cylinder.", "fields": [R, H], "module": "cylinder_volume", "function": "cylinder_volume"},
    {"id": "sphere_volume", "group": "Geometry", "name": "Sphere volume", "summary": "Find the volume of a sphere.", "fields": [R], "module": "sphere_volume", "function": "sphere_volume"},
    {"id": "factorial", "group": "Numbers", "name": "Factorial", "summary": "Multiply all whole numbers from one up to your number.", "fields": [field("Whole number", True)], "module": "factorial", "function": "factorial"},
    {"id": "fibonacci", "group": "Numbers", "name": "Fibonacci sequence", "summary": "Generate a sequence with the requested number of terms.", "fields": [field("Number of terms", True)], "module": "fibonacci", "function": "fibonacci"},
    {"id": "is_prime", "group": "Numbers", "name": "Prime number check", "summary": "Check whether a whole number is prime.", "fields": [field("Whole number", True)], "module": "is_prime", "function": "prime"},
    {"id": "gcd", "group": "Numbers", "name": "Greatest common divisor", "summary": "Find the largest whole number that divides both values.", "fields": [field("First whole number", True), field("Second whole number", True)], "module": "gcd", "function": "gcd"},
    {"id": "lcm", "group": "Numbers", "name": "Least common multiple", "summary": "Find the smallest common multiple of two whole numbers.", "fields": [field("First whole number", True), field("Second whole number", True)], "module": "lcm", "function": "lcm"},
    {"id": "combination", "group": "Numbers", "name": "Combination", "summary": "Choose items where order does not matter.", "fields": [field("Total items", True), field("Items to choose", True)], "module": "combination", "function": "combination"},
    {"id": "permutation", "group": "Numbers", "name": "Permutation", "summary": "Choose items where order matters.", "fields": [field("Total items", True), field("Items to choose", True)], "module": "permutation", "function": "permutation"},
]
BY_ID = {item["id"]: item for item in OPERATIONS}
NUMBER_PATTERN = re.compile(r"^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$")


class InputError(ValueError):
    pass


def parse_number(value, integer=False):
    text = str(value).strip()
    if not text or len(text) > 100 or not NUMBER_PATTERN.fullmatch(text):
        raise InputError("Please enter a valid number in each field.")
    try:
        if re.fullmatch(r"[+-]?\d+", text):
            result = int(text)
        else:
            result = float(text)
    except (ValueError, OverflowError):
        raise InputError("Please enter a valid number in each field.")
    if isinstance(result, float) and not math.isfinite(result):
        raise InputError("Please enter a finite number.")
    if integer:
        if isinstance(result, float):
            if not result.is_integer():
                raise InputError("Please use whole numbers for this calculation.")
            result = int(result)
    return result


def check_limits(operation_id, args):
    # Bound the expensive student algorithms so the local interface stays responsive.
    if operation_id in {"factorial", "fibonacci"}:
        limit = 500 if operation_id == "factorial" else 200
        if args[0] > limit:
            raise InputError(f"For this calculation, please use a number up to {limit}.")
    if operation_id in {"combination", "permutation"} and args[0] > 300:
        raise InputError("For this calculation, please use at most 300 total items.")
    if operation_id == "is_prime" and abs(args[0]) >= 10**12:
        raise InputError("Please use a whole number with at most 12 digits for this check.")
    if operation_id == "power":
        base, exponent = args
        if abs(exponent) > 1000:
            raise InputError("Please use an exponent between −1000 and 1000.")
        if base and abs(base) > 1 and exponent > 0 and exponent * math.log10(abs(base)) > 1000:
            raise InputError("That result is too large to display. Try smaller values.")


def run_operation(operation_id, values):
    spec = BY_ID.get(operation_id)
    if spec is None:
        raise InputError("Please choose an available operation.")
    if not isinstance(values, list) or len(values) != len(spec["fields"]):
        raise InputError("Please enter a number in each field.")
    args = [parse_number(value, item["integer"]) for value, item in zip(values, spec["fields"])]
    check_limits(operation_id, args)
    # The supplied project has no add.py. Prefer a student's add function if it is
    # later added; use a small local fallback until then. No operation file is changed.
    try:
        if operation_id == "add" and util.find_spec("operations.add") is None:
            result = args[0] + args[1]
        else:
            module = import_module("operations." + spec["module"])
            result = getattr(module, spec["function"])(*args)
    except (ImportError, AttributeError, SyntaxError):
        raise InputError("This operation is not available in this copy of Calculator Master.")
    except (ValueError, ZeroDivisionError, OverflowError, TypeError):
        raise InputError("This calculation could not be completed. Please check your numbers.")
    if isinstance(result, str) and result.lower() == "error":
        raise InputError("This calculation could not be completed. Please check your numbers.")
    if isinstance(result, bool):
        return {"display": "Yes, it is prime" if result else "No, it is not prime", "value": None}
    if isinstance(result, (int, float)):
        if isinstance(result, float) and not math.isfinite(result):
            raise InputError("That result is too large to display. Try smaller values.")
        raw = str(result)
        display = format(result, ".12g") if isinstance(result, float) else raw
        return {"display": display, "value": raw}
    if isinstance(result, (list, tuple)):
        return {"display": ", ".join(str(item) for item in result), "value": None}
    raise InputError("This operation returned a result that cannot be displayed.")


class Handler(BaseHTTPRequestHandler):
    def send_data(self, body, content_type, status=200):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, payload, status=200):
        self.send_data(json.dumps(payload, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8", status)

    def do_GET(self):
        if self.path == "/api/operations":
            public = [{key: value for key, value in spec.items() if key not in {"module", "function"}} for spec in OPERATIONS]
            self.send_json({"operations": public})
            return
        files = {"/": ("index.html", "text/html; charset=utf-8"),
                 "/style.css": ("style.css", "text/css; charset=utf-8"),
                 "/app.js": ("app.js", "text/javascript; charset=utf-8"),
                 "/world.png": ("world.png", "image/png"),
                 "/lab-cover.png": ("lab-cover.png", "image/png")}
        item = files.get(self.path)
        if item is None:
            self.send_error(404)
            return
        try:
            self.send_data((ASSETS / item[0]).read_bytes(), item[1])
        except OSError:
            self.send_error(404, "Interface files not found")

    def do_POST(self):
        if self.path != "/api/calculate":
            self.send_error(404)
            return
        origin = self.headers.get("Origin")
        permitted_origins = {f"http://127.0.0.1:{self.server.server_port}", f"http://localhost:{self.server.server_port}"}
        if origin and origin not in permitted_origins:
            self.send_error(403)
            return
        if self.headers.get_content_type() != "application/json":
            self.send_error(415)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 32768:
                raise ValueError("Invalid request size")
            data = json.loads(self.rfile.read(length))
            if not isinstance(data, dict):
                raise ValueError("Invalid request")
            result = run_operation(data.get("operation"), data.get("values"))
        except InputError as error:
            self.send_json({"error": str(error)}, 400)
            return
        except (ValueError, TypeError, json.JSONDecodeError):
            self.send_json({"error": "Please check your input and try again."}, 400)
            return
        self.send_json(result)

    def log_message(self, format, *args):
        pass


def main():
    if not (BASE_DIR / "operations").is_dir():
        print("Could not find the operations folder. Put calculator_gui.py next to it.", file=sys.stderr)
        return 1
    if not (ASSETS / "index.html").is_file():
        print("Could not find the calculator_gui folder. Put it next to calculator_gui.py.", file=sys.stderr)
        return 1
    try:
        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    except OSError as error:
        print(f"Could not start the local interface: {error}", file=sys.stderr)
        return 1
    url = f"http://127.0.0.1:{server.server_port}/"
    print("Calculator Master is ready.", flush=True)
    print(f"Open this address if your browser does not open automatically: {url}", flush=True)
    print("Keep this window open. Press Ctrl+C here to stop.", flush=True)
    threading.Timer(0.35, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nCalculator Master has stopped.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
