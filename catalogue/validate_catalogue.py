import sys
import yaml

REQUIRED = ["name", "description", "owner", "steward", "classification",
            "source", "retention", "lawful_basis", "columns"]

with open("catalogue/catalogue.yaml") as f:
    datasets = yaml.safe_load(f)

errors = []
for d in datasets:
    for field in REQUIRED:
        if not d.get(field):
            errors.append(f"{d.get('name', '?')}: missing '{field}'")

print(f"{'Dataset':<25}{'Owner':<35}{'Classification'}")
print("-" * 85)
for d in datasets:
    print(f"{d['name']:<25}{d['owner']:<35}{d['classification']}")
    pii_cols = [c["name"] for c in d["columns"] if c.get("pii")]
    print(f"   PII columns: {', '.join(pii_cols)}")

if errors:
    print("\nFAILED:")
    for e in errors:
        print(" -", e)
    sys.exit(1)

print("\nCatalogue check passed")