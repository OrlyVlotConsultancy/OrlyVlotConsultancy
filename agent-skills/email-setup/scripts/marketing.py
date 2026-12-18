"""Hulpfuncties voor de mailadapter. Offline, geen mail of netwerk."""
from hashlib import sha256
import hmac
from math import ceil, sqrt
import re
from urllib.parse import urlsplit, parse_qsl, urlencode, urlunsplit


def code(value):
    if not isinstance(value, str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,62}", value):
        raise ValueError("Gebruik een vaste niet-persoonlijke campagnecode")
    return value


def tag(url, *, landing, campaign, step, variant, link, source="nieuwsbrief"):
    """Alleen voor vooraf gecontroleerde, openbare HTTPS-landingspagina's."""
    if any(c.isspace() or ord(c)<32 for c in url):
        raise ValueError("Gebruik een geldige, gecodeerde URL")
    u = urlsplit(url)
    if (u.scheme != "https" or not u.hostname or u.username is not None
            or u.password is not None or "\\" in url or u.netloc != u.hostname
            or landing != "https://" + u.hostname + u.path
            or re.search(r"unsubscribe|afmeld|uitschrijf|token|password|login|confirm|verify|bevestig|checkout|reset|/u/",u.path,re.I)):
        raise ValueError("Geen toegestane openbare landingspagina")
    if variant not in ("a", "b", "basis"):
        raise ValueError("Ongeldige variant")
    tags = {"utm_source":code(source), "utm_medium":"email", "utm_campaign":code(campaign),
            "utm_content":"_".join(map(code,(step,variant,link)))}
    # Behoud andere queryvelden bytegetrouw. Conflicten vragen controle.
    found = set()
    for key, value in parse_qsl(u.query,keep_blank_values=True):
        if re.search(r"token|signat|^sig$|x-amz-|email|auth|secret|password|session|address|^key$|^code$|^uid$",key,re.I):
            raise ValueError("Beveiligde of persoonlijke link uitsluiten")
        if key.lower().startswith("utm_"):
            if key in found or key not in tags or tags[key] != value:
                raise ValueError("Afwijkende of dubbele UTM-tag, kies één bron")
            found.add(key)
    extra = urlencode({k:v for k,v in tags.items() if k not in found})
    query = u.query + ("&" if extra and u.query else "") + extra
    return urlunsplit(u._replace(query=query))


def group(secret, experiment, contact_id):
    """Stabiele 50/50-kans per deelnemer. Sla de eerste toewijzing ook op."""
    if not isinstance(secret,bytes) or len(secret)<16 or not contact_id:
        raise ValueError("Gebruik een serversleutel en een intern contact-ID")
    seed = (code(experiment)+"\0"+str(contact_id)).encode()
    return "ab"[hmac.new(secret,seed,sha256).digest()[0] % 2]


def plan(volume, baseline, target):
    """Benadering bij twee onafhankelijke proporties, tweezijdig 5%, power 80%."""
    if type(volume) is not int or volume<0 or not 0 < baseline < target < 1:
        raise ValueError("Controleer volume en proporties")
    p=(baseline+target)/2
    n=ceil(((1.959964*sqrt(2*p*(1-p))+
             0.841621*sqrt(baseline*(1-baseline)+target*(1-target))) /
            (target-baseline))**2)
    return {"voorstellen": volume>=200, "per_variant":n, "totaal":2*n}


if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser(description="Bereken het benodigde aantal unieke personen per testgroep")
    parser.add_argument("volume",type=int)
    parser.add_argument("baseline",type=float,help="Bestaande verhouding, bijvoorbeeld 0.30")
    parser.add_argument("target",type=float,help="Doel, bijvoorbeeld 0.40")
    args=parser.parse_args()
    print(plan(args.volume,args.baseline,args.target))
