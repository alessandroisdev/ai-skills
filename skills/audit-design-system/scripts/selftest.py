#!/usr/bin/env python3
import copy, json, subprocess, sys, tempfile, unittest
from pathlib import Path
sys.dont_write_bytecode=True
import report, inventory

def fixture():
    a=json.loads((report.ROOT/"assets/assessment-template.json").read_text(encoding="utf-8"))
    a.update(project_id="fixture",scope_key="same-scope",baseline_key="same-baseline",run_id="1",date="2026-01-01",revision="demo",scope="fixture",baseline="fixture",coverage_manifest="coverage.json")
    for c in a["criteria"]:
        c.update(status="assessed",universe_key=c["id"]+"-units",manifest="units.json",evidence=["fixture:1"],notes="",**{"pass":1})
    return a

def finding():
    return {"id":"DS-01","criterion":"C01","related_criteria":[],"severity":"high","title":"<script>alert(1)</script>","locations":["src:1"],"evidence":"fixture","rule":"fixture","impact":"fixture","cause":"fixture","recommendation":"fixture","acceptance":"fixture","effort":"P","dependencies":[],"before":"<button>","after":"<x-ui.button>"}

class Test(unittest.TestCase):
    def test_total(self):
        r=report.score(fixture())["result"]["overall"]
        self.assertEqual((r["score"],r["coverage"],r["upper"],r["band"]["label"]),(100,100,100,"Excelente"))
    def test_unknown(self):
        a=fixture(); a["criteria"][0].update(status="unknown",notes="limitação",**{"pass":0})
        r=report.score(a)["result"]["overall"]
        self.assertEqual((r["score"],r["coverage"],r["upper"],r["observed"],r["conclusive"]),(97,97,100,100,False))
    def test_na(self):
        a=fixture(); c=a["criteria"][4]; c.update(status="na",notes="sem overlays",**{"pass":0})
        r=report.score(a)["result"]["overall"]; self.assertEqual(r["applicable_weight"],98); self.assertEqual(r["score"],100)
    def test_partial(self):
        a=fixture(); a["criteria"][0].update(partial=1,notes="parcial",**{"pass":0}); a["findings"]=[finding()]
        self.assertEqual(report.score(a)["result"]["overall"]["score"],98.5)
    def test_recheck(self):
        a=fixture(); a["criteria"][0].update(fail=1,**{"pass":0}); a["findings"]=[finding()]
        old=report.score(a); b=fixture(); b["run_id"]="2"
        new=report.score(b,old); self.assertEqual(new["finding_history"]["DS-01"]["status"],"unverified")
        b["rechecks"]=[{"id":"DS-01","status":"resolved","evidence":"retest"}]
        new=report.score(b,old); self.assertEqual(new["result"]["comparison"]["delta"],3); self.assertTrue(new["result"]["comparison"]["comparable"])
        self.assertEqual(new["finding_history"]["DS-01"]["status"],"resolved")
        b["criteria"][0]["universe_key"]="changed"; self.assertFalse(report.score(b,old)["result"]["comparison"]["comparable"])
    def test_validation(self):
        a=fixture(); a["criteria"][0]["pass"]=True
        with self.assertRaises(ValueError): report.score(a)
        a=fixture(); a["criteria"][0].update(fail=1,**{"pass":0})
        with self.assertRaises(ValueError): report.score(a)
    def test_html_escaping(self):
        a=fixture(); a["criteria"][0].update(fail=1,**{"pass":0}); a["findings"]=[finding()]
        h=report.html(report.score(a)); self.assertNotIn("<script>alert",h); self.assertIn("&lt;script&gt;",h)
    def test_bands(self):
        for n,label in [(0,"Muito ruim"),(39.99,"Muito ruim"),(40,"Ruim"),(60,"Regular"),(75,"Bom"),(90,"Excelente"),(100,"Excelente")]:
            self.assertEqual(report.band(n)["label"],label)
    def test_inventory_and_cli(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t); (root/"example.blade.php").write_text('<button style="color:#fff">OK</button>')
            (root/".env").write_text("SECRET=secret")
            (root/"node_modules").mkdir(); (root/"node_modules/foo.js").write_text("alert(1)")
            d=inventory.scan(root,root/"inventory.json",100000,100,set())
            self.assertEqual(d["scanned_files"],1); self.assertIn("blade",d["stacks"]); self.assertEqual(d["aggregate_candidate_lines"]["hardcoded_color"],1)
            self.assertNotIn("SECRET=secret",json.dumps(d))
            a=fixture(); p=root/"input.json"; p.write_text(json.dumps(a))
            subprocess.run([sys.executable,str(report.ROOT/"scripts/report.py"),str(p),"--out",str(root/"run")],check=True,capture_output=True)
            self.assertTrue((root/"run/relatorio.html").is_file())
if __name__=="__main__": unittest.main(verbosity=2)
