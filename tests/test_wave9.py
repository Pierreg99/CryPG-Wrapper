import pathlib
import tempfile
import unittest
from unittest.mock import MagicMock
from adapters.database import VectorStore,postgres_lookup
class DatabaseTests(unittest.TestCase):
    def test_persistence_and_ranking(self):
        with tempfile.TemporaryDirectory() as d:
            path=pathlib.Path(d)/"vectors.sqlite"
            with VectorStore(path,2) as store:
                store.put("b",[0,1]);store.put("a",[1,0]);store.put("c",[-1,0])
                self.assertEqual([x[0] for x in store.search([1,0])],["a","b","c"])
                store.put("b",[1,0])
            with VectorStore(path,2) as store:
                self.assertEqual([x[0] for x in store.search([1,0],2)],["a","b"])
                for bad in ([0,0],[1],[float("nan"),1],[True,1],[10**500,1]):
                    with self.assertRaises(ValueError):store.put("x",bad)
                with self.assertRaises(ValueError):store.search([1,0],21)
            with self.assertRaises(ValueError):VectorStore(path,3)
    def test_postgres_parameter_contract(self):
        conn=MagicMock()
        cur=conn.cursor.return_value.__enter__.return_value
        cur.fetchone.return_value=(1,)
        name="x' OR 1=1 --"
        self.assertEqual(postgres_lookup(conn,name),1)
        cur.execute.assert_called_once_with("SELECT version FROM registry WHERE name = %s",(name,))
        cur.fetchone.return_value=None
        self.assertIsNone(postgres_lookup(conn,"missing"))
        with self.assertRaises(ValueError):postgres_lookup(conn,"")
if __name__=="__main__":unittest.main()
