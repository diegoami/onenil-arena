import json
from pathlib import Path
import unittest
from policy import formation, intervention, verify


class Policy(unittest.TestCase):
    def test_selection(self):
        self.assertEqual(formation('GSCCbBDmM¢$'),'532')
        self.assertEqual(formation('GCCbBmMF¢$$'),'541')

    def test_cover(self):
        defenders={'Kanerva':'C','Gordon':'b'}
        bench={'Baker':'S'}
        self.assertEqual(intervention(defenders,bench,'injury',1),('replace injured player','Baker'))
        for event,subs in [('dismissal',2),('injury',0)]:
            self.assertEqual(intervention(defenders,bench,event,subs),('reposition','Kanerva'))
        self.assertEqual(intervention({'Townsley':'S'},bench,'attack',2,True),('retain','Townsley'))
        self.assertEqual(intervention({'Martyn':'G'},bench,'dismissal',1),('stop',None))

    def test_recorded_boards(self):
        for shape in ('532','541'):
            path=Path(__file__).parent/shape
            frames={v['frame']:v['lines'] for v in map(json.loads,(path/'pages.jsonl').read_text().splitlines())}
            marks=json.loads((path/'marks.jsonl').read_text())
            cards=marks['after']
            opp=frames['01-opponent']
            targets={opp[j][61:72].strip():j for j in range(2,12)}
            pairs={i:targets[name] for i,name,_ in marks['requests'] if name!='Protect zone'}
            args=frames['01-openXI'],cards,opp,pairs,marks['gaps']
            self.assertEqual(verify(*args),shape=='541')
            cards[1]['mark']='Coyle'
            with self.assertRaises(ValueError):
                verify(*args)
            cards[1]['mark']=''
            args[0][22]=args[0][22].replace('man to man','zonal')
            with self.assertRaises(ValueError):
                verify(*args)
