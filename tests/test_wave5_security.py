import time
import unittest
from adapters.provider_gate import Request,Approval,Ledger,invoke

class Security(unittest.TestCase):
    def test_denial_before_reserve(self):
        for provider,model,error in [("gemini","bad:model",ValueError),("ollama","test-model",PermissionError)]:
            req=Request(provider,model,"hello",32)
            ledger=Ledger(10)
            approval=Approval(req.fingerprint(),10,time.time()+60)
            with self.assertRaises(error):
                invoke(req,approval,ledger,key="fake",live=True)
            self.assertEqual(ledger.remaining,10)
    def test_failure_retains_estimate(self):
        req=Request("openai","test-model","hello",32)
        ledger=Ledger(10)
        approval=Approval(req.fingerprint(),10,time.time()+60)
        def fail(*args):raise TimeoutError("fixture")
        with self.assertRaises(TimeoutError):invoke(req,approval,ledger,key="fake",live=True,transport=fail)
        self.assertEqual(ledger.remaining,0)
        with self.assertRaises(PermissionError):invoke(req,approval,ledger,key="fake",live=True,transport=fail)
if __name__=="__main__":unittest.main()
