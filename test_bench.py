import unittest
from fractions import Fraction
from bench import cases, forward, backward, reference, score, prompt

class BenchmarkTests(unittest.TestCase):
    def test_determinism(self):
        self.assertEqual(cases(123,15),cases(123,15))
        self.assertNotEqual(cases(123,15),cases(124,15))

    def test_independent_references(self):
        for seed in range(10):
            task = cases(seed,20)
            answer = {c["id"]:{k:v/100 for k,v in reference(c).items()} for c in task["cases"]}
            self.assertEqual(score(task,answer)["passed"],60)
            self.assertEqual(score(task,answer)["complete_cases"],20)

    def test_one_month(self):
        c = {"id":"a","premium":100,"benefit":100000,"blocks":[{"months":1,"death_bps":200,"lapse_bps":1000,"interest_bps":100}]}
        a = forward(c)
        self.assertEqual(a["pv_premiums"],100)
        self.assertEqual(a["pv_claims"],Fraction(200000,101))
        self.assertEqual(a["pv_net"],100-Fraction(200000,101))
        self.assertEqual(reference(c),{"pv_premiums":10000,"pv_claims":198020,"pv_net":-188020})

    def test_zero_decrements(self):
        c = {"id":"b","premium":100,"benefit":1,"blocks":[{"months":2,"death_bps":0,"lapse_bps":0,"interest_bps":0}]}
        self.assertEqual(reference(c),{"pv_premiums":20000,"pv_claims":0,"pv_net":20000})

    def test_variable_rates(self):
        c = {"id":"c","premium":100,"benefit":1000,"blocks":[{"months":1,"death_bps":1000,"lapse_bps":2000,"interest_bps":1000},{"months":1,"death_bps":2000,"lapse_bps":0,"interest_bps":0}]}
        a = forward(c)
        self.assertEqual(a["pv_premiums"],100+Fraction(720,11))
        self.assertEqual(a["pv_claims"],Fraction(2440,11))
        reference(c)

    def test_scoring(self):
        task=cases(1,2)
        ans={c["id"]:{k:v/100 for k,v in reference(c).items()} for c in task["cases"]}
        self.assertEqual(score(task,ans)["passed"],6)
        ans["case_0001"]["pv_net"]+=1
        self.assertEqual(score(task,ans)["passed"],5)
        self.assertEqual(score(task,{})["passed"],0)
        ans["case_0001"]["pv_net"]=True
        self.assertEqual(score(task,ans)["passed"],5)
        self.assertEqual(score(task,{"case_0001":{"pv_net":float("nan")}})["passed"],0)
        self.assertNotIn("reference",prompt(task).lower())

if __name__ == "__main__":
    unittest.main()
