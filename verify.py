"""Run from any directory with Python 3.11 or later."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
def read(path):
    return json.loads((root / path).read_text(encoding="utf-8"))

studies = read("studies.json")["studies"]
assert len({s["id"] for s in studies}) == len(studies)
for study in studies:
    meta = read(study["metadata"])
    folder = Path(study["metadata"]).parent
    assert meta["identifier"] == study["id"]
    assert meta["subjectOf"]["url"] == study["article"]
    assert (root / study["methodology"]).is_file()
    for item in meta["distribution"]:
        file = folder / "data" / item["name"]
        assert item["contentUrl"].endswith("/" + file.as_posix())
        assert hashlib.sha256((root / file).read_bytes()).hexdigest() == item["sha256"]

old = read("seo_audit_raw_data.json")
current = read("mena-agency-audit/data/seo_audit_raw_data.json")
names = []
for tier, count in current["audit_metadata"]["counts"].items():
    assert old[tier] == current[tier] and len(old[tier]) == count
    names.extend(row["name"] for row in old[tier])
assert len(names) == len(set(names)) == 26
assert old["audit_metadata"]["total_entities_analyzed"] == 28
print("June: 26 named records verified, original claim of 28 unresolved.")
subprocess.run([sys.executable, str(root / "uae-mobile/scripts/verify.py")], check=True)
subprocess.run([sys.executable, str(root / "digital-friction/verify.py")], check=True)
