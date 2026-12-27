"""Per-use review of evidence. No inference of measurement validity from metadata."""
import argparse, csv, json, math
from pathlib import Path
from datetime import date
from jsonschema import Draft202012Validator, FormatChecker
F=Path(__file__).resolve().parent
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
master={r['check_id'] for r in read(F/'checklist_master.csv')}
common='A01 A02 A03 A04 M01 M05 O01'.split()
starts={row['Profile'].split()[0]:[item.strip().split()[0] for item in row['Starting checks'].split(',')] for row in read(F.parent/'tables/source/Table4.csv')}
anchors={k for group in starts.values() for k in group}
if set(starts)!={f'P{i}' for i in range(7)} or not anchors<=master:raise ValueError('Check Table 4')
yes='supported within the stated conditions'
no='not supported'
maybe='undetermined'
fields='assessment_id product_id version measurand_id profile check_id criticality applicability applicability_reason_code applicability_reason reporting_status verification_status evidence_type evidence_ref independence evaluation_scope metric value unit threshold uncertainty lower upper operator decision_rule notes next_check assessor date approver approval_date framework_version contradiction'.split()
def enum(x):return {'enum':x.split()}
props={k:{'type':'string'} for k in fields}
for k in 'assessment_id product_id version measurand_id evaluation_scope assessor'.split():props[k]['pattern']=r'\S'
props['contradiction']=enum("none demonstrated absent_evidence")
props.update(profile=enum('P0 P1 P2 P3 P4 P5 P6'),check_id={'enum':sorted(master)},criticality=enum('required recommended'),applicability=enum('applicable not_applicable undetermined'),applicability_reason_code={'enum':['','quantity_absent','method_not_used','other']},reporting_status=enum('reported partial not_reported not_accessible'),verification_status=enum('pass fail fail_by_construction inconclusive not_evaluated not_applicable'),operator=enum('le ge categorical none'),date={'type':'string','format':'date'},framework_version={'const':'1.0.0'},evidence_type={'type':'array','uniqueItems':True,'items':enum('metadata theory internal_consistency held_out_observation independent_reference sensitivity repeatability other')})
schema={'$schema':'https://json-schema.org/draft/2020-12/schema','type':'array','minItems':1,'items':{'type':'object','properties':props,'required':fields,'additionalProperties':False}}
Draft202012Validator.check_schema(schema)
validator=Draft202012Validator(schema,format_checker=FormatChecker())
def require(r,names):
    if any(not isinstance(r.get(k),str) or not r[k].strip() for k in names.split()):raise ValueError(r.get('check_id','Input')+' requires '+names)
def status(r):
    s=r['verification_status']
    if r['approval_date'] and date.fromisoformat(r['approval_date'])!=date.fromisoformat(r['date']):
        raise ValueError('Record the assessment snapshot on the signed exemption date')
    if s!='fail_by_construction' and r['contradiction']!='none':raise ValueError('Unexpected contradiction code')
    if r['applicability']=='not_applicable':
        require(r,'applicability_reason_code applicability_reason approver approval_date')
        if r['approver']==r['assessor'] or s!='not_applicable':raise ValueError('Invalid exemption')
        return s
    if s=='not_applicable':raise ValueError('Unexplained exemption')
    pending=s in ('inconclusive','not_evaluated')
    numerical=r['operator'] in ('le','ge')
    if pending and not numerical:
        if any(r[k].strip() for k in ('lower','upper')):raise ValueError('Bounds without operator')
        return s
    if r['applicability']!='applicable' or r['reporting_status'] not in ['reported','partial']:raise ValueError('No applicable evidence')
    require(r,'metric evidence_ref independence decision_rule')
    evidence=set(r['evidence_type'])
    if not evidence:raise ValueError('Missing evidence type')
    if s=='fail_by_construction':
        require(r,'notes next_check')
        if 'theory' not in evidence or r['operator']!='categorical':raise ValueError('Specify the logical premise')
        return 'fail' if r['contradiction']=='demonstrated' else 'inconclusive'
    substantive=evidence-{'metadata','other'}
    if r['operator']=='categorical':
        require(r,'value threshold notes')
        if (r['check_id'] in anchors|{'M05','M01','O01'}) and not substantive:return 'inconclusive'
        equal=r['value'].strip()==r['threshold'].strip()
        return s if (s=='pass')==equal else 'inconclusive'
    if not numerical:raise ValueError('Missing comparison rule')
    require(r,'unit uncertainty')
    lo,v,hi,t=[float(r[k]) for k in ['lower','value','upper','threshold']]
    if not all(map(math.isfinite,[lo,v,hi,t])) or not lo<=v<=hi:raise ValueError('Invalid interval')
    if not substantive:return 'inconclusive'
    good,bad=(hi<=t,lo>t) if r['operator']=='le' else (lo>=t,hi<t)
    if bad:return 'fail'
    return s if pending else ('pass' if good else 'inconclusive')
identity='assessment_id product_id version measurand_id profile'.split()
def role_conflict(r,req,roles):
    evidence=set(r['evidence_type'])
    if not evidence - {'metadata','other'}:return False
    strict=bool({'independent_reference','held_out_observation'} & evidence)
    if strict and 'internal_consistency' in evidence:return True
    if r['check_id']=='M05' and req['requires_independence']=='yes' and not strict:return True
    refs=[x for x in roles if x.get('product')==r['product_id'] and x.get('product_version')==r['version']
          and x.get('source')==req['reference'] and x.get('independent_for')==r['measurand_id']]
    if not refs or any(x.get('role') not in ('held_out','comparison','control','training','model','internal')
            or r['evidence_ref'] not in (x['source'],x.get('evidence_link')) for x in refs):return True
    if not strict:return False
    return any(x.get('role')!='held_out' or x.get('shared_priors')!='none' or x.get('training_use')!='none'
        or r['evidence_ref'] not in (x['source'],x.get('evidence_link'))
        or str(x.get('withheld_units') or '').strip().lower() in ('','n/a','na','none','unknown','unresolved','not applicable') for x in refs)

def checked(rows):
    if not isinstance(rows,list) or any(not isinstance(r,dict) for r in rows):raise ValueError('Expected rows')
    rows=[dict(r,evidence_type=r['evidence_type'].split()) if isinstance(r.get('evidence_type'),str) else r for r in rows]
    err=next(validator.iter_errors(rows),None)
    if err:raise ValueError(f'Invalid observation {list(err.path)}: {err.message}')
    return rows

def result(rows,req,roles=()):
    if not isinstance(req,dict) or req.get('branch')!='use':raise ValueError('Supply one complete use requirement')
    require(req,' '.join(identity)+' quantity required_checks requires_independence decision_rule reference unit tolerance')
    if req['profile'] not in starts:raise ValueError('Unknown profile')
    need=set(req['required_checks'].split())
    if not need<=master:raise ValueError('Unknown check')
    op=req['decision_rule']
    if op not in ('le','ge','categorical'):raise ValueError('Use only the frozen code le, ge or categorical')
    if req['requires_independence'] not in ('yes','no'):raise ValueError('Specify independence')
    if op=='categorical':
        if req['unit']!='category' or req['tolerance']!='none':raise ValueError('Categorical needs category units and no tolerance')
    elif not math.isfinite(float(req['tolerance'])) or float(req['tolerance'])<0:raise ValueError('Invalid limit for nonnegative metrics')
    if rows:rows=checked(rows)
    ids={r['check_id'] for r in rows}
    if len(ids)!=len(rows) or any(r[k]!=req[k] for r in rows for k in identity):raise ValueError('Mixed or duplicate observations')
    if any((r['criticality']=='required')!=(r['check_id'] in need) for r in rows):raise ValueError('Frozen list mismatch')
    minimum=set(common+starts[req['profile']])
    missing=sorted((need-ids)|(minimum-need))
    eff={}; exclusions={}; conflicts=[]; overrides=[]
    for r in rows:
        k=r['check_id']; reported=r['verification_status']; operator=r['operator']
        if reported=='not_applicable':exclusions[k]=r['applicability_reason']+' / '+r['approver']
        if k=='M05' and operator in ('le','ge','categorical') and reported!='not_applicable':
            if r['decision_rule']!=op:raise ValueError('Observation must repeat frozen operator')
            if op=='categorical' and (r['unit']!='category' or r['lower'] or r['upper']):raise ValueError('Quantitative category')
        if k=='M05' and operator=='categorical' and op!='categorical':raise ValueError('Numerical M05 requires a numerical operator')
        if operator in ('le','ge') or (k=='M05' and reported in ('pass','fail')):
            if operator!=op:raise ValueError('Rule conflicts with the frozen requirement')
            if op!='categorical' and (r['unit'].strip()!=req['unit'].strip() or float(r['threshold'])!=float(req['tolerance'])):
                raise ValueError('Unit or threshold mismatch')
        val=status(r)
        if val in ('pass','fail') and reported!='fail_by_construction' and role_conflict(r,req,roles):
            conflicts.append(k)
            if val=='pass':val='inconclusive'
        if val=='pass' and (r['reporting_status']=='partial' or reported=='fail'):
            val='inconclusive'
        if reported=='fail' and val!='fail':
            conflicts.append(k);val='inconclusive'
        if reported!=val:overrides.append(k)
        eff[k]=val
    verdicts={eff[k] for k in need&ids}
    decision=maybe
    if 'fail' in verdicts:decision=no
    elif not missing and verdicts=={'pass'}:decision=yes
    reason='' if decision!=maybe else ('missing' if missing else 'conflict' if conflicts else
           'not_evaluated' if 'not_evaluated' in verdicts else 'required_exemption' if 'not_applicable' in verdicts else 'inconclusive')
    return dict(product_id=req["product_id"],version=req["version"],assessment_id=req["assessment_id"],use_decision=decision,undetermined_reason=reason,missing=missing,na_count=len(exclusions),
                na_reasons=exclusions,effective=eff,recorded={r['check_id']:r['verification_status'] for r in rows},
                conflicts=sorted(set(conflicts)),overrides=overrides)

def combine(records):
    if not records:return maybe
    if not isinstance(records,(list,tuple)) or any(not isinstance(x,dict) for x in records):raise ValueError('Use linked result records')
    for x in records:require(x,'assessment_id product_id version use_decision')
    if len({(x['product_id'],x['version']) for x in records})!=1 or len({x['assessment_id'] for x in records})!=len(records):
        raise ValueError('Different products, versions or duplicate assessment')
    decisions=[x['use_decision'] for x in records]
    if any(x not in (yes,no,maybe) for x in decisions):raise ValueError('Invalid use decision')
    return no if no in decisions else yes if all(x==yes for x in decisions) else maybe

def evaluate(p,req,roles=()):
    rows=json.loads(p.read_text(encoding='utf-8-sig')) if p.suffix=='.json' else read(p)
    rows=checked(rows)
    if not rows:raise ValueError('Empty file')
    matches=[r for r in req if r.get('assessment_id')==rows[0]['assessment_id']]
    if len(matches)!=1:raise ValueError('One requirement row per assessment')
    m=matches[0]
    require(m,' '.join(identity)+' branch')
    for k in identity:
        if m[k]!=rows[0][k]:raise ValueError('Assessment mismatch')
    if m['branch']=='report':
        validator.validate(rows)
        if len(rows)!=1 or rows[0]['check_id']!='A01':raise ValueError('Report expects A01 only')
        r=rows[0]
        identified=r['reporting_status']=='reported' and all(r[k].strip() for k in ['metric','value','unit','evidence_ref'])
        return dict(identification='quantity identified' if identified else 'incomplete',use_decision='',undetermined_reason='',na_count=0,na_reasons={})
    if m['branch']!='use':raise ValueError('Unknown branch')
    return result(rows,m,roles)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--requirements',type=Path,default=F/'examples/requirements.csv')
    ap.add_argument('--roles',type=Path)
    ap.add_argument('--out',type=Path,default=F/'build')
    ap.add_argument('files',type=Path,nargs='*')
    args=ap.parse_args()
    rp=args.roles or args.requirements.with_name('reference_roles.csv')
    roles=read(rp) if rp.exists() else []
    reports={p.name:evaluate(p,read(args.requirements),roles) for p in args.files or sorted((F/'examples').glob('*.json'))}
    args.out.mkdir(parents=True,exist_ok=True)
    if len(reports)!=len(args.files) and args.files:raise ValueError('Duplicate input file names')
    dest=args.out/'decisions.json'
    if dest.resolve() in {p.resolve() for p in args.files+[args.requirements,rp]}:raise ValueError('Output would overwrite input')
    dest.write_text(json.dumps(reports,indent=2),encoding='utf8')
    print(dest)



