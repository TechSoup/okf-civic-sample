#!/usr/bin/env python3
"""Convert TechSoup organization bundles into Philanthropy Data Commons
(PDC) field-value JSON.

Usage (from the repository root):
    python3 examples/pdc/bundle_to_pdc.py <org_folder>
    python3 examples/pdc/bundle_to_pdc.py --all

Example:
    python3 examples/pdc/bundle_to_pdc.py synthetic-frogtown-community-table

What it reads:
    organizations/<org_folder>/    the bundle's markdown frontmatter
    pdc-data-dictionary.md         crosswalk: TechSoup field -> PDC short code
    pdc-base-fields.md             PDC base fields: label, data type, etc.

The two .md files are read from this script's own folder, so it works
from any current directory. A blank short code in the crosswalk means the
field has no PDC equivalent and is left out.

What it writes:
    examples/pdc/sample-output/<org_folder>_pdc.json

The output is a JSON list of field values, in the shape of a PDC field
value as the PDC API returns it. Values PDC's server assigns itself (ids,
createdAt, createdBy, changemakerId, batchId, isValid) are left out. Each
item of a list becomes its own entry. Every value is text, as in PDC's own
data. goodAsOf is always null: the bundles don't say when each value was
last known to be true. A crosswalk row for `(body)` sends a file's written
content (the text after its frontmatter) as one value. batch.notes is the bundle file and field the
value came from, then " | " and the run label, in the pattern of PDC's
own data ("okf-civic-sample bundle_to_pdc.py execution <time in ms>"). Money amounts
use PDC's currency format, e.g. "430000.00 USD" (see MONEY_FIELDS).

Needs only the Python standard library and PyYAML (pip install pyyaml).
"""

import argparse
import copy
import datetime
import fnmatch
import json
import os
import re
import sys
import time

import yaml

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(os.path.dirname(SCRIPT_DIR))
ORGANIZATIONS_DIR = os.path.join(REPO_ROOT, "organizations")
CROSSWALK_PATH = os.path.join(SCRIPT_DIR, "pdc-data-dictionary.md")
BASE_FIELDS_PATH = os.path.join(SCRIPT_DIR, "pdc-base-fields.md")
OUTPUT_DIR = os.path.join(SCRIPT_DIR, "sample-output")

# Money amounts are written in PDC's currency format ("430000.00 USD") when
# the base field's data type is currency, and also for these fields, which
# PDC types as string, so all amounts look the same.
MONEY_FIELDS = {"organization_operating_budget"}

# The crosswalk name for a file's written content (the text after its
# frontmatter), e.g. "| `(body)` | `initiative_description` |".
BODY_FIELD = "(body)"

# Output: a JSON list with one FIELD_TEMPLATE entry per mapped value, in the
# shape of a PDC field value as the PDC API returns it.
FIELD_TEMPLATE = {
    "file": None,
    "batch": {
        "notes": None,
        "source": {
            "label": "TechSoup",
            "dataProvider": {
                "name": "TechSoup",
                "shortCode": "techsoup",
            },
            "dataProviderShortCode": "techsoup",
        },
    },
    "value": None,
    "goodAsOf": None,
    "baseField": {
        "label": None,
        "category": None,
        "dataType": "string",
        "shortCode": None,
        "description": "",
        "localizations": {},
        "valueRelevanceHours": None,
        "sensitivityClassification": None,
    },
    "baseFieldShortCode": None,
}


# --- Reading the markdown tables -----------------------------------------

def table_cells(line):
    """Split one markdown table row into stripped cells, or return None."""
    line = line.strip()
    if not (line.startswith("|") and line.endswith("|")):
        return None
    return [c.strip() for c in line[1:-1].split("|")]


def is_separator(cells):
    return all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c)


def unquote(cell):
    """Remove surrounding backticks: `x` -> x."""
    return cell.strip().strip("`").strip()


def load_crosswalk(path):
    """Return (rows, headings). rows is a list of (file pattern, field path,
    short code) for every crosswalk row that has a short code; headings is
    every file the crosswalk names. Sections are the "## <file>" headings;
    a heading that isn't a .md file ends the current section."""
    rows = []
    headings = []
    current_file = None
    with open(path, encoding="utf-8") as f:
        for line in f:
            heading = re.match(r"^##\s+(.+?)\s*$", line)
            if heading:
                name = heading.group(1)
                current_file = name if name.endswith(".md") else None
                if current_file:
                    headings.append(current_file)
                continue
            if current_file is None:
                continue
            cells = table_cells(line)
            if not cells or len(cells) < 2 or is_separator(cells):
                continue
            field, code = unquote(cells[0]), unquote(cells[1])
            if field == "TechSoup field" or not code:
                continue
            rows.append((current_file, field, code))
    return rows, headings


def load_categories(path):
    """Return {display name: API value} from the Categories table, e.g.
    "Organizational Data" -> "organization"."""
    names = {}
    if not os.path.exists(path):
        return names
    columns = None
    with open(path, encoding="utf-8") as f:
        for line in f:
            cells = table_cells(line)
            if not cells:
                columns = None
            elif is_separator(cells):
                continue
            elif "API Value" in cells:
                columns = {name: i for i, name in enumerate(cells)}
            elif columns:
                name = cells[columns["Category"]]
                value = unquote(cells[columns["API Value"]])
                if name and value:
                    names[name] = value
    return names


def load_base_fields(path):
    """Return {short code: base field info} from the base fields table.
    Columns are found by their header names, so their order doesn't matter.
    A category's display name is replaced by its API value when the
    Categories table gives one."""
    fields = {}
    if not os.path.exists(path):
        return fields
    categories = load_categories(path)
    columns = None
    with open(path, encoding="utf-8") as f:
        for line in f:
            cells = table_cells(line)
            if not cells:
                columns = None
                continue
            if is_separator(cells):
                continue
            if "Short Code" in cells:
                columns = {name.split(" (")[0]: i for i, name in enumerate(cells)}
                continue
            if columns is None:
                continue

            def col(name):
                i = columns.get(name)
                return cells[i] if i is not None and i < len(cells) else ""

            code = unquote(col("Short Code"))
            if code:
                fields[code] = {
                    "label": col("Label"),
                    "category": categories.get(col("Category"), col("Category")),
                    "dataType": col("Data Type") or "string",
                    "description": col("Description"),
                    "sensitivityClassification": col("Sensitivity") or None,
                }
    return fields


# --- Reading a bundle -------------------------------------------------------

def extract_frontmatter(path):
    """Return the YAML frontmatter of a markdown file as a dict, or None."""
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    if not lines or lines[0].strip() != "---":
        return None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            try:
                data = yaml.safe_load("\n".join(lines[1:i]))
            except yaml.YAMLError as e:
                print(f"  warning: YAML error in {path}: {e}", file=sys.stderr)
                return None
            return data if isinstance(data, dict) else None
    return None


def extract_body(path):
    """Return the text after a markdown file's frontmatter, trimmed of
    leading and trailing whitespace (PDC marks such whitespace invalid)."""
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return "\n".join(lines[i + 1:]).strip()
    return "\n".join(lines).strip()


def bundle_files(org_path):
    """Return {path relative to the bundle: frontmatter} for every .md file.
    The file's written content (everything after the frontmatter) is added
    under the key BODY_FIELD, so the crosswalk can map it like a field."""
    result = {}
    for dirpath, _, filenames in os.walk(org_path):
        for fn in sorted(filenames):
            if fn.endswith(".md"):
                full = os.path.join(dirpath, fn)
                rel = os.path.relpath(full, org_path).replace(os.sep, "/")
                fm = extract_frontmatter(full)
                if fm is not None:
                    fm[BODY_FIELD] = extract_body(full)
                    result[rel] = fm
    return dict(sorted(result.items()))


def match_files(pattern, files, named):
    """Files matching a crosswalk heading. A placeholder such as "<project>"
    matches any file name except those other headings name explicitly
    (`named`), so technical-volunteers/<project>.md skips constraints.md.
    index.md files have no frontmatter fields to map, so they never match."""
    if "<" not in pattern:
        return [pattern] if pattern in files else []
    glob = re.sub(r"<[^>]+>", "*", pattern)
    return [f for f in files if fnmatch.fnmatch(f, glob) and f not in named
            and not f.endswith("/index.md")]


def resolve(data, path):
    """Return every value at a field path such as "x-civic.budget.amount" or
    "x-civic.operating_locations[].country". Lists are flattened."""
    values = [data]
    for part in path.split("."):
        is_list = part.endswith("[]")
        key = part[:-2] if is_list else part
        next_values = []
        for v in values:
            if not isinstance(v, dict) or key not in v:
                continue
            item = v[key]
            if is_list:
                next_values.extend(item if isinstance(item, list) else [item])
            else:
                next_values.append(item)
        values = next_values
    flat = []
    for v in values:
        flat.extend(v if isinstance(v, list) else [v])
    return [v for v in flat if v is not None and v != ""]


def as_text(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (datetime.date, datetime.datetime)):
        return value.isoformat()
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False, default=str)
    return str(value)


def as_money(data, field, amount):
    """Write an amount in PDC's currency format: two decimals, a space, and
    the ISO 4217 code, e.g. "430000.00 USD". The code comes from the bundle:
    a "currency" next to the amount (x-civic.budget.currency), or else
    x-civic.budget_currency. With no code in the bundle, the amount is left
    as it is."""
    parent = field.rsplit(".", 1)[0] if "." in field else ""
    found = resolve(data, f"{parent}.currency") if parent else []
    if not found:
        found = resolve(data, "x-civic.budget_currency")
    try:
        number = float(amount)
    except (TypeError, ValueError):
        return amount
    if not found:
        return amount
    return f"{number:.2f} {str(found[0]).upper()}"


# --- Building the output ----------------------------------------------------

def build(org_name, crosswalk, named, base_fields, run_label, warnings):
    org_path = os.path.join(ORGANIZATIONS_DIR, org_name)
    files = bundle_files(org_path)
    out = []

    for pattern, field, code in crosswalk:
        for rel in match_files(pattern, files, named):
            for value in resolve(files[rel], field):
                entry = copy.deepcopy(FIELD_TEMPLATE)
                entry["baseFieldShortCode"] = code
                entry["batch"]["notes"] = (
                    f"organizations/{org_name}/{rel}#{field} | {run_label}")
                base = entry["baseField"]
                base["shortCode"] = code
                info = base_fields.get(code)
                if info:
                    base.update(info)
                else:
                    warnings.add(f"short code not in base fields list: {code}")
                if code in MONEY_FIELDS or base["dataType"] == "currency":
                    value = as_money(files[rel], field, value)
                entry["value"] = as_text(value)
                out.append(entry)
    return out


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    target = parser.add_mutually_exclusive_group(required=True)
    target.add_argument("org_folder", nargs="?", help="Folder name under organizations/")
    target.add_argument("--all", action="store_true", help="Convert every organization")
    parser.add_argument("--base-fields", default=BASE_FIELDS_PATH,
                        help="Base fields file to use (default: pdc-base-fields.md)")
    parser.add_argument("-o", "--output-dir", default=OUTPUT_DIR,
                        help="Where to write the JSON (default: sample-output/)")
    args = parser.parse_args()

    if args.all:
        orgs = sorted(d for d in os.listdir(ORGANIZATIONS_DIR)
                      if os.path.isdir(os.path.join(ORGANIZATIONS_DIR, d)))
    else:
        org = os.path.basename(args.org_folder.rstrip("/"))
        if not os.path.isdir(os.path.join(ORGANIZATIONS_DIR, org)):
            sys.exit(f"Error: no folder named {org} under organizations/")
        orgs = [org]

    crosswalk, headings = load_crosswalk(CROSSWALK_PATH)
    named = {h for h in headings if "<" not in h}
    base_fields = load_base_fields(args.base_fields)
    warnings = set()
    if not base_fields:
        warnings.add(f"no base fields found in {args.base_fields}; "
                     "every type defaults to string")

    # One label per run, in the pattern of PDC's own batch notes, e.g.
    # "data-scripts charityNavigator.ts execution 1784322881731": repository,
    # script, and the run's start time in milliseconds.
    run_label = f"okf-civic-sample bundle_to_pdc.py execution {int(time.time() * 1000)}"

    os.makedirs(args.output_dir, exist_ok=True)
    for org in orgs:
        result = build(org, crosswalk, named, base_fields, run_label, warnings)
        path = os.path.join(args.output_dir, f"{org}_pdc.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
            f.write("\n")
        shown = os.path.relpath(path, REPO_ROOT)
        if shown.startswith(".."):
            shown = os.path.abspath(path)
        print(f"Wrote {shown} "
              f"({len(result)} fields)", file=sys.stderr)

    for w in sorted(warnings):
        print(f"warning: {w}", file=sys.stderr)


if __name__ == "__main__":
    main()
