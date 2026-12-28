"""Lokale berekening, uitsluitend geaggregeerde gegevens. Python 3.9+."""
import json
import sys
from decimal import Decimal as D, ROUND_CEILING

def number(x):
    if isinstance(x, bool) or not isinstance(x, (int, float, D)):
        raise ValueError("Gebruik getallen of laat het veld weg")
    x = D(str(x))
    if not x.is_finite() or x < 0:
        raise ValueError("Ongeldig of negatief bedrag")
    return x

def calc(data):
    keys = "orderwaarde doel_roas bijdrage_per_order vaste_kosten orders kosten omzet conversiekans saldo reserve waarschuwing_uren daguitgaven start_over_uren".split()
    if not isinstance(data, dict) or set(data)-set(keys):
        raise ValueError("Controleer de veldnamen")
    a = {k:number(v) for k,v in data.items() if k != 'daguitgaven' and v is not None}
    def has(*names): return all(x in a for x in names)
    if a.get('conversiekans',0)>1 or a.get('orders',0)%1:
        raise ValueError("Kans moet tussen 0 en 1 liggen en orders moeten geheel zijn")
    if any(a.get(k,1)==0 for k in ('doel_roas','orderwaarde','waarschuwing_uren')):
        raise ValueError("Doel, orderwaarde en waarschuwingsvenster moeten positief zijn")
    out={}
    if has('orderwaarde','doel_roas'):
        cpa=a['orderwaarde']/a['doel_roas']
        out['doel_cpa']=cpa
        if has('conversiekans'):out['doel_cpl']=cpa*a['conversiekans']
    if has('kosten','omzet') and a['kosten']:
        out['gemeten_roas']=a['omzet']/a['kosten']
    if has('kosten','orders') and a['orders']:
        out['gemeten_cpa']=a['kosten']/a['orders']
    if has('bijdrage_per_order'):
        b=a['bijdrage_per_order']
        out['break_even_cpa_voor_vaste_kosten']=b
        if b and has('orderwaarde'):out['break_even_roas_voor_vaste_kosten']=a['orderwaarde']/b
        if has('orders','vaste_kosten'):
            pool=b*a['orders']-a['vaste_kosten']
            out['beschikbaar_voor_media']=max(D(0),pool)
            if pool>0 and has('orderwaarde'):
                out['break_even_roas_incl_vast']=a['orderwaarde']*a['orders']/pool
            if 'doel_cpa' in out and a['orders']:
                out['resultaat_op_doel']=pool-a['orders']*out['doel_cpa']
            if has('kosten'):out['resultaat_na_media']=pool-a['kosten']
    if 'daguitgaven' in data:
        if not isinstance(data['daguitgaven'],list) or not data['daguitgaven'] or not has('saldo','reserve'):
            raise ValueError("Vul saldo, reserve en een lijst met daguitgaven in")
        days=list(map(number,data['daguitgaven']))
        cash=a['saldo']
        hours=None
        for i,spend in enumerate(days):
            if spend and spend>=cash:
                hours=a.get('start_over_uren',0)+D(24)*(i+cash/spend)
                break
            cash-=spend
        total=sum(days)
        out['raming_resterende_kosten']=total
        out['advies_bijstorten']=max(D(0),total+a['reserve']-a['saldo']).quantize(D('.01'),rounding=ROUND_CEILING)
        out['uren_tot_leeg']=hours if hours is not None else 'niet binnen de ingevoerde periode'
        if has('waarschuwing_uren'):
            out['tegoed_alarm']=hours is not None and hours<a['waarschuwing_uren']
    if not out:
        raise ValueError("Onvoldoende invoer voor een berekening")
    return {k:str(v.quantize(D('0.01'))) if isinstance(v,D) else v for k,v in out.items()}

if __name__ == '__main__':
    try:
        if len(sys.argv)!=2: raise ValueError("Gebruik python reken.py invoer.json")
        with open(sys.argv[1], encoding='utf-8-sig') as f:
            print(json.dumps(calc(json.load(f,parse_float=D)),indent=2,ensure_ascii=False))
    except (OSError,ValueError,ArithmeticError) as e:
        sys.exit("Controleer invoer: "+str(e))
