import os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from wine_route.core import plan, demo_data, chart_svg
from wine_route.web import PAGE
ROOT=os.path.join(os.path.dirname(__file__),"..")
class TestWine(unittest.TestCase):
    def setUp(self): self.r=plan(demo_data())
    def test_driver_never_tastes(self):
        for x in self.r["items"]: self.assertNotIn(x["driver"], x["tasters"])
    def test_rotation(self):
        self.assertEqual([x["driver"] for x in self.r["items"]], ["Ana","Bruno","Carla","Ana"])
    def test_timeline_and_cost(self):
        self.assertEqual(self.r["items"][0]["arrive"], "10:35")
        self.assertEqual(self.r["total_drive_min"], 120)
        self.assertEqual(self.r["total_tasting_cost"], (45+38+52+30)*2)
    def test_single_driver_warning(self):
        d=demo_data(); d["drivers"]=["Ana"]; r=plan(d)
        self.assertTrue(any("single driver" in w for w in r["warnings"]))
        self.assertEqual(r["total_tasting_cost"], 0)
    def test_invalid(self):
        with self.assertRaises(ValueError): plan({"drivers":[],"stops":demo_data()["stops"]})
        with self.assertRaises(ValueError): plan({"drivers":["Ana"],"stops":[]})
    def test_chart_deterministic(self): self.assertEqual(chart_svg(self.r), chart_svg(plan(demo_data())))
    def test_i18n_parity(self):
        blocks=re.findall(r'"(en|pt|es)": \{([^}]*)\}', PAGE)
        self.assertEqual([b[0] for b in blocks], ["en","pt","es"])
        keys=[set(re.findall(r'"(\w+)":', b[1])) for b in blocks]
        self.assertEqual(keys[0], keys[1]); self.assertEqual(keys[0], keys[2])
        self.assertIn("localStorage", PAGE); self.assertIn('data-lang="es"', PAGE)
    def test_readmes_link(self):
        for f in ["README.md","README.pt-BR.md","README.es.md"]:
            t=open(os.path.join(ROOT,f),encoding="utf-8").read()
            for other in ["README.md","README.pt-BR.md","README.es.md"]: self.assertIn(other,t)
if __name__=="__main__": unittest.main()
