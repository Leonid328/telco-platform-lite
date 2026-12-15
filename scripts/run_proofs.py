#!/usr/bin/env python3
"""Task 2 auditor + bonus IDP outputs."""
import os, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
tmp = Path(tempfile.mkdtemp(prefix="hw14-"))
os.environ["KEYS_DIR"] = str(tmp / "keys")
os.environ["AUDIT_DB"] = str(tmp / "audit.db")
sys.path.insert(0, str(ROOT))

from platform_lite import security
import httpx

PROOF = ROOT / "proof"
PROOF.mkdir(exist_ok=True)

security.ensure_keys()
bob = security.issue_token("bob@telco.com", "telco-crm", "operator")
ivan = security.issue_token("ivan@telco.com", "telco-crm", "auditor")

port = 8101
url = f"http://127.0.0.1:{port}"
srv = subprocess.Popen(
    [sys.executable, "-m", "uvicorn", "platform_lite.gateway:app", "--port", str(port), "--log-level", "warning"],
    cwd=ROOT, env=os.environ.copy(), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
)
try:
    for _ in range(40):
        try:
            if httpx.get(url + "/health", timeout=1).status_code == 200:
                break
        except Exception:
            time.sleep(0.3)
    else:
        sys.exit("gateway down")

    r = httpx.get(url + "/v1/customers/at-risk?n=5", headers={"Authorization": f"Bearer {bob}"})
    if r.status_code != 200:
        sys.exit(f"at-risk {r.status_code} {r.text}")
    cid = r.json()["customers"][0]["customer_id"]
    httpx.post(url + "/v1/models/churn-predictor/predict",
               headers={"Authorization": f"Bearer {bob}"}, json={"customer_id": cid})

    lines = []
    lines.append("TOKEN = security.issue_token('ivan@telco.com', 'telco-crm', 'auditor')")
    lines.append(f"ivan token prefix: {ivan[:24]}...")
    lines.append(f"seed customer_id: {cid}")
    lines.append("")
    cases = [
        ("GET", f"/v1/audit/customers/{cid}", None, 200),
        ("POST", "/v1/models/churn-predictor/predict", {"customer_id": cid}, 403),
        ("GET", "/v1/billing/usage", None, 403),
    ]
    for method, path, body, expect in cases:
        kwargs = {"headers": {"Authorization": f"Bearer {ivan}"}}
        if body is not None:
            kwargs["json"] = body
        resp = httpx.request(method, url + path, **kwargs)
        snippet = resp.text[:400]
        lines.append(f"{method} {path}")
        lines.append(f"  HTTP {resp.status_code} (expect {expect}) {'OK' if resp.status_code == expect else 'FAIL'}")
        lines.append(f"  {snippet}")
        lines.append("")
    (PROOF / "task2_auditor.txt").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
finally:
    srv.terminate()

idp_out = []
for man in ["idp_requests/prod-ok.yaml", "idp_requests/prod-single-replica.yaml",
            "idp_requests/good-retention-agent.yaml", "idp_requests/bad-shadow-llm.yaml"]:
    p = subprocess.run([sys.executable, "tools/idp_validate.py", man], cwd=ROOT, capture_output=True, text=True)
    idp_out.append(f"$ python tools/idp_validate.py {man}\nexit={p.returncode}\n{p.stdout}{p.stderr}\n")
(PROOF / "bonus_idp.txt").write_text("\n".join(idp_out), encoding="utf-8")
print("\n".join(idp_out))
