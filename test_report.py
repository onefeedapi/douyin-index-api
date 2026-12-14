import unittest
from report import rows, request, safe


class TestExport(unittest.TestCase):
    def test_multi(self):
        op, p = request('咖啡, 茶','2026-01-01','2026-01-08',False)
        self.assertEqual(p['keywords'], '咖啡,茶')
        self.assertNotIn('keyword', p)

    def test_bounds(self):
        for terms in ['a,b,c,d,e,f', 'a,', ' ']:
            with self.assertRaises(ValueError):
                request(terms,'2026-01-01','2026-01-08',False)

    def test_missing_and_zero(self):
        pts = [dict(date=f'2026-01-0{i}',search_index=s) for i,s in [(1,10),(2,5),(3,0),(4,3),(6,7),(7,None)]]
        result = list(rows({'data':{'items':[dict(keyword='test',points=pts[::-1])]}}))
        self.assertEqual([r[-1] for r in result[1:]], [None,-50,-100,None,None,None])

    def test_related(self):
        self.assertEqual(request('茶',None,'2026-01-01',True)[1],dict(keyword='茶',until='2026-01-01'))
        self.assertEqual(list(rows({'data':{'items':[dict(keyword='茶叶',rank=1)]}},True))[1][1],'茶叶')

    def test_error(self):
        with self.assertRaises(ValueError):
            list(rows({'code':'error'}))

    def test_csv(self):
        self.assertEqual(safe('=1+1'), "'=1+1")
