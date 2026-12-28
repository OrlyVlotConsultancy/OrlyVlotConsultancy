"""Indicaties voor één vooraf geplande proef met twee onafhankelijke groepen."""
from argparse import ArgumentParser
from math import ceil, sqrt, erfc
from statistics import NormalDist

def proef(basis, doel, verkeer):
    if not (0 < basis < 100 and 0 < doel < 100 and basis != doel and verkeer > 0):
        raise ValueError("Kies twee verschillende percentages tussen 0 en 100 en een positief dagvolume.")
    p, q = basis / 100, doel / 100
    delta = abs(q - p)
    if delta < 1e-8:
        raise ValueError("Verschil te klein voor deze indicatie.")
    m = (p+q)/2
    z = NormalDist().inv_cdf
    n = ceil(((z(.975)*sqrt(2*m*(1-m)) + z(.80)*sqrt(p*(1-p)+q*(1-q))) / delta)**2)
    if min(p, q, 1-p, 1-q)*n < 10:
        raise ValueError("Te kleine verwachte aantallen voor de normale benadering. Gebruik een passende exacte berekening.")
    return n, ceil(2*n/verkeer)

def verdeling(a,b):
    if min(a,b)<0 or a+b<20:
        raise ValueError("Deze benadering vereist niet-negatieve aantallen en minstens 20 toewijzingen.")
    return erfc(abs(a-b)/sqrt(2*(a+b)))

def effect(a,na,b,nb):
    if not (0 <= a <= na and 0 <= b <= nb and min(na,nb)>0):
        raise ValueError("Gebruik per groep het aantal kopers en het positieve aantal toegewezen deelnemers.")
    if verdeling(na,nb)<.01:
        raise ValueError("Verdachte 50/50-verdeling. Controleer eerst toewijzing en meetverlies. Geen effectbesluit.")
    def wilson(k,n):
        z=NormalDist().inv_cdf(.975)
        p=k/n
        mid=(p+z*z/(2*n))/(1+z*z/n)
        w=z*sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
        return p,max(0,mid-w),min(1,mid+w)
    pa,la,ua=wilson(a,na)
    pb,lb,ub=wilson(b,nb)
    d=pb-pa
    return d,d-sqrt((pb-lb)**2+(ua-pa)**2),d+sqrt((ub-pb)**2+(pa-la)**2)

def main():
    parser=ArgumentParser(description=__doc__)
    args=parser.add_subparsers(dest='actie',required=True)
    t=args.add_parser('proef',help='Basis en doel in procenten, unieke geschikte deelnemers per dag in totaal')
    t.add_argument('basis',type=float)
    t.add_argument('doel',type=float)
    t.add_argument('verkeer',type=int)
    v=args.add_parser('verdeling',help='Toegewezen aantallen voor een vooraf afgesproken 50/50-verdeling')
    v.add_argument('a',type=int)
    v.add_argument('b',type=int)
    e=args.add_parser('effect',help='Kopers A, toegewezen A, kopers B, toegewezen B. Alleen vaste onafhankelijke 50/50-proef.')
    for key in ('a','na','b','nb'):
        e.add_argument(key,type=int)
    try:
        x=parser.parse_args()
        if x.actie=='proef':
            n,dagen=proef(x.basis,x.doel,x.verkeer)
            print(f"Circa {n} per groep, {2*n} totaal, minstens {dagen} wervingsdagen.")
            print("Benadering voor een binaire uitkomst, vaste eindmeting, 50/50, tweezijdig 5% en 80% power. Tel conversievertraging apart mee.")
        elif x.actie=='effect':
            d,lo,hi=effect(x.a,x.na,x.b,x.nb)
            rel=f"{100*d*x.na/x.a:+.2f}%" if x.a else 'onbepaald bij nul kopers in A'
            print(f"B minus A {100*d:+.2f} procentpunt. Relatief {rel}.")
            print(f"95%-interval Newcombe [{100*lo:.2f}, {100*hi:.2f}] procentpunt.")
            print("Controleer opzet, eindmoment, zakelijke grens en ongewenste effecten. Geen automatisch winnaarbesluit.")
        else:
            p=verdeling(x.a,x.b)
            print(f"Controle geplande 50/50-toewijzing, Pearson-benadering, p = {p:.5g}.")
            print("Onderzoek toewijzing en meetverlies." if p<.01 else "Geen sterk signaal bij de indicatieve grens 0,01. Dit bewijst geen correcte randomisatie.")
            print("Geen toets van verkoopverschil. Niet toepassen op algoritmische verdeling.")
    except (ValueError,ArithmeticError) as err:
        parser.error(str(err))

if __name__=='__main__':
    main()
