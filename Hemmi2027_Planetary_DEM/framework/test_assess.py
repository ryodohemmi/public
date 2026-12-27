"""Synthetic checks of the release-record logic. Run with python test_assess.py."""
from assess import *
from copy import deepcopy
from tempfile import TemporaryDirectory
from jsonschema import ValidationError

def suite():
    req=read(F/'examples/requirements.csv')[1]
    req=dict(req,product_id='example',version='v1',reference='sample',decision_rule='le')
    base=json.loads((F/'examples/ARISTARCH10_use.json').read_text(encoding='utf-8'))
    for r in base:
        r.update(product_id='example',version='v1',reporting_status='reported',operator='categorical',metric='scope',
                 value='verified',threshold='verified',verification_status='pass',evidence_type=['independent_reference'],
                 evidence_ref='sample',independence='reserved',decision_rule='match',notes='fixture',assessor='reviewer')
        if r['check_id']=='M05':
            r.update(metric='P95',decision_rule='le',operator='le',lower='1.2',upper='1.8',value='1.5',threshold='2',unit='degree',uncertainty='interval')
    role=dict(product='example',product_version='v1',source='sample',role='held_out',shared_priors='none',training_use='none',
              withheld_units='sample',independent_for=req['measurand_id'])
    def check(label,expect,rows=None,m=req,roles=[role],key='M05',**kw):
        x=deepcopy(base if rows is None else rows)
        if kw:next(r for r in x if r['check_id']==key).update(kw)
        try:d=result(x,m,roles); v=d['use_decision']
        except (ValueError,ValidationError):v='reject'
        assert v==expect,(label,v,expect)
        print(label,'OK',v)
    check('00',yes)
    # A rejected row must fail schema validation before decision logic.
    for key, value in [('framework_version','old'), ('date','2026-02-30'),
                       ('extra_column','unused'), ('evidence_type',['unknown_kind'])]:
        invalid=deepcopy(base)
        invalid[0][key]=value
        try:
            checked(invalid)
        except ValueError as exc:
            assert str(exc).startswith('Invalid observation'),str(exc)
        else:
            raise AssertionError('schema accepted '+key)
        print('schema',key,'OK rejected')
    east=json.loads((F/'examples/HRSC_Triplet_East.json').read_text(encoding='utf8'))
    east_req=next(row for row in read(F/'examples/requirements.csv') if row['assessment_id']=='HRSC_Triplet_East')
    next(row for row in east if row['check_id']=='M05')['evidence_type']=['metadata']
    assert result(east,east_req,read(F/'examples/reference_roles.csv'))['use_decision']==maybe
    print('East metadata OK undetermined')
    flex=dict(req,requires_independence='no')
    sensitive=[dict(r,evidence_type=['sensitivity']) for r in base]
    check('S8b',maybe,sensitive,flex,[])
    check('S8c',maybe,[dict(r,evidence_type=['held_out_observation']) for r in base],flex,[])
    comp=[dict(role,role='comparison')]
    check('S8d',yes,sensitive,flex,comp)
    check('S8e',maybe,sensitive,flex,comp,key='N03',evidence_ref='different')
    check('S8f',maybe,sensitive,flex,[dict(role,role='')])
    check('S8g',maybe,sensitive,req,comp)
    check('S8h',maybe,sensitive,flex,[dict(role,product_version='other')])
    check('S8i',maybe,base,flex,comp)
    omit=dict(applicability='not_applicable',applicability_reason_code='other',applicability_reason='fixture',approver='other',approval_date=base[0]['date'],verification_status='not_applicable')
    check('01',maybe,[dict(r,**omit) for r in base])
    check('01b',maybe,[base[0]]+[dict(r,**omit) for r in base[1:]])
    check('01c',maybe,**omit)
    check('02',maybe,[base[0]]+[dict(r,verification_status='not_evaluated') for r in base[1:]])
    check('03',maybe,base[:-1])
    for name,k in [('04a','K04'),('04b','N03')]:
        check(name,maybe,[r for r in base if r['check_id']!=k],dict(req,required_checks=req['required_checks'].replace(k,'')))
    extra=dict(base[0],check_id='C01',criticality='recommended',verification_status='fail')
    check('05',yes,base+[extra])
    check('05b','reject',base+[dict(extra,operator='le',threshold='2',unit='degree',lower='1',value='NaN',upper='3',uncertainty='fixture')])
    check('06',maybe,reporting_status='partial')
    check('07a',maybe,key='K04',evidence_type=['metadata'])
    check('07b',maybe,evidence_type=['internal_consistency'])
    check('07b_roles',maybe,roles=[dict(role,role='control')])
    check('07b_missing',maybe,roles=[])
    check('07c',maybe,evidence_type=['metadata'],lower='2.5',value='3',upper='4')
    for n,(l,v,h,target) in enumerate([(2.5,3,4,no),(1,1.2,1.8,yes),(1,1.5,2,yes),(1,2,3,maybe),(2,2,3,maybe)]):
        check('08'+'abcde'[n],target,lower=str(l),value=str(v),upper=str(h))
    check('09a','reject',unit='deg')
    check('09b','reject',key='N03',unit='m',operator='le',threshold='2')
    check('10a','reject',threshold='5')
    check('10b','reject',operator='categorical')
    check('11','reject',operator='ge',lower='2.5',value='3',upper='4')
    check('11ge',no,decision_rule='ge',operator='ge',m=dict(req,decision_rule='ge'))
    check('11ge_bound',yes,decision_rule='ge',operator='ge',m=dict(req,decision_rule='ge'),lower='2',value='2',upper='3')
    check('12a','reject',upper='inf');check('12b','reject',value='NaN')
    check('13a','reject',**dict(omit,approver=''));check('13b','reject',**dict(omit,approval_date='2099-01-01',approver='reviewer'))
    check('14','reject',base+base[:1]);check('15a','reject',product_id='different')
    check('15b','reject',version='v2');check('15c','reject',version='')
    logical=dict(contradiction='demonstrated',verification_status='fail_by_construction',operator='categorical',evidence_type=['theory'],notes='same observations used to fit and check the datum',next_check='reserve data')
    check('16a',no,key='N03',**logical)
    check('16a_limit','reject',**logical)
    check('16b',maybe,key='N03',**dict(logical,contradiction='absent_evidence',notes='no data available'))
    def joint(v):return combine([dict(assessment_id=str(i),product_id='D',version='1',use_decision=y) for i,y in enumerate(v)])
    assert joint([yes,no])==no and joint([yes,maybe])==maybe and joint([yes,yes])==yes and joint([])==maybe
    print('17 OK compound')
    with TemporaryDirectory() as td:
        p=Path(td)/'f.csv'
        with p.open('w',newline='',encoding='utf8') as stream:
            w=csv.DictWriter(stream,fieldnames=fields);w.writeheader()
            for r in base:w.writerow(dict(r,evidence_type=' '.join(r['evidence_type'])))
        for n in ['19a','19b']:
            if n=='19b':
                p=p.with_suffix('.json');p.write_text(json.dumps(base),encoding='utf-8-sig')
            assert evaluate(p,[req],[role])==result(base,req,[role]);print(n,'OK')
    check('20',maybe,verification_status='fail');check('21',maybe,key='A01',value='condition NOT met')
    check('23',maybe,[dict(r,verification_status='not_evaluated') for r in base])
    check('empty',maybe,[])
    for p in sorted((F/'examples').glob('*.json')):
        d=evaluate(p,read(F/'examples/requirements.csv'),read(F/'examples/reference_roles.csv'))
        if p.stem.startswith('HRSC'):
            # Hand-specified outcomes from the published widths and missing local test.
            state,gate={'HRSC_Pair':(no,'fail'),'HRSC_Triplet':(maybe,'pass'),
                        'HRSC_Triplet_East':(no,'fail')}[p.stem]
            assert d['use_decision']==state and d['effective']['M05']==gate and not d['conflicts']
            assert d['effective']['A01']==d['effective']['A04']=='pass'
            assert d['effective']['K04']=='not_evaluated' and d['effective']['N03']=='inconclusive'
        elif p.stem.endswith('_use'):
            assert d['use_decision']==maybe and d['undetermined_reason']=='not_evaluated'
            assert {k for k,v in d['effective'].items() if v=='pass'}=={'A01','A04'}
            assert list(d['effective'].values()).count('not_evaluated')==8
        else:assert d['identification']=='quantity identified'
        assert d==json.loads((F/'expected_decisions.json').read_text(encoding='utf8'))[p.name]
        print(p.name,'OK',d['use_decision'] or d['identification'])
    tests=json.loads((F/'regression.json').read_text(encoding='utf8'))
    for label,c in tests.items():
        def run(z):
            return result(z['rows'],z['req'],z['roles'])
        try:
            if 'joint' in c:
                rec=[run(z) for z in c['joint']]
                assert [z['use_decision'] for z in rec]==[yes,no]
                outcome=combine(rec)
            elif 'combine' in c:outcome=combine(c['combine'])
            else:outcome=run(c)['use_decision']
        except ValueError:outcome='reject'
        assert outcome==c['want'], (label,outcome,c['want'])
        print(label,'OK',outcome)
if __name__=='__main__':suite()


