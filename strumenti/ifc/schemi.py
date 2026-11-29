#!/usr/bin/env python3
"""Librerie IFC 2x3 e IFC 4 di BIM News, e tipi + Property Set per tutte e tre le versioni (2x3, 4, 4.3).

Legge lo schema da IfcOpenShell (pip install ifcopenshell openpyxl), riusa i testi nostri della libreria 4.3
(struttura_classi.tsv, testi/classi.tsv, struttura_valori.tsv, testi/valori*.tsv) e aggiunge quelli delle classi
e dei valori che in 4.3 non esistono più (testi_storici/classi.tsv e testi_storici/valori.tsv).
Uscite in manuali/libreria-ifc/: ifc-2x3-map.json, ifc-4-map.json, IFC-2x3-library.xlsx, IFC-4-library.xlsx,
e aggiunge tipi e Pset a ifc-4.3-map.json e IFC-4.3-library.xlsx (da lanciare DOPO genera.py).
Uso: python3 strumenti/ifc/genera.py && python3 strumenti/ifc/schemi.py      (--manca elenca solo i testi mancanti)
"""
import json, os, sys, glob
from collections import OrderedDict
import ifcopenshell, ifcopenshell.ifcopenshell_wrapper as W, ifcopenshell.util.doc as DOCU, ifcopenshell.util.pset as PS

H = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(H, "..", ".."))
OUT = os.path.join(ROOT, "manuali", "libreria-ifc")
SCHEMI = [("2x3", "IFC2X3", "IFC 2x3 TC1", "ISO 16739:2005 (ISO/PAS)"), ("4", "IFC4", "IFC 4 ADD2 TC1", "ISO 16739-1:2018"), ("4.3", "IFC4X3_ADD2", "IFC 4.3 ADD2", "ISO 16739-1:2024")]
PSNAME = {"IFC2X3": "IFC2X3", "IFC4": "IFC4", "IFC4X3_ADD2": "IFC4X3"}
# classi rinominate o fuse in 4.3: da dove prendere i testi
ALIAS = {"IfcBuildingElement": "IfcBuiltElement", "IfcBuildingElementType": "IfcBuiltElementType"}
AUTO = {"USERDEFINED": ("User defined", "Definito dall'utente",
                        "Tipo che non è nell'elenco: si scrive nell'attributo ObjectType dell'oggetto (o ElementType del tipo).",
                        "Type not in the list: write it in the object's ObjectType attribute (or the type's ElementType)."),
        "NOTDEFINED": ("Not defined", "Non definito", "Tipo non ancora deciso o non noto.", "Type not yet decided or not known.")}


def tsv(path, n):
    rows = []
    if not os.path.exists(path):
        return rows
    for line in open(path, encoding="utf-8"):
        line = line.rstrip("\n")
        if line and not line.startswith("#"):
            f = line.split("\t")
            rows.append((f + [""] * n)[:n])
    return rows


def testi43():
    C = {}
    for c, it, sup, ab, enum, dep in tsv(os.path.join(H, "struttura_classi.tsv"), 6):
        C[c] = dict(it=it)
    for c, en, di, de in tsv(os.path.join(H, "testi", "classi.tsv"), 4):
        C[c].update(en=en, di=di, de=de)
    for c, it, en, di, de in tsv(os.path.join(H, "testi_storici", "classi.tsv"), 5):
        C[c] = dict(it=it, en=en, di=di, de=de)
    V = {}
    for c, v, it, dep in tsv(os.path.join(H, "struttura_valori.tsv"), 4):
        V[(c, v)] = dict(it=it)
    for fp in sorted(glob.glob(os.path.join(H, "testi", "valori*.tsv"))):
        for c, v, en, di, de, itc in tsv(fp, 6):
            V.setdefault((c, v), {}).update(en=en, di=di, de=de)
            if itc:
                V[(c, v)]["it"] = itc
    for c, v, it, en, di, de in tsv(os.path.join(H, "testi_storici", "valori.tsv"), 6):
        V[(c, v)] = dict(it=it, en=en, di=di, de=de)
    return C, V


def base(n):
    n = ALIAS.get(n, n)
    for s in ("StandardCase", "ElementedCase"):
        if n.endswith(s):
            return n[: -len(s)]
    return n


def enum_of(e):
    for a in e.all_attributes():
        if a.name() == "PredefinedType":
            t = a.type_of_attribute()
            for _ in range(6):
                if hasattr(t, "enumeration_items"):
                    return list(t.enumeration_items()), t.name()
                t = t.declared_type() if hasattr(t, "declared_type") else None
                if t is None:
                    break
    return [], ""


def anc(e):
    o = []
    while e:
        o.append(e.name()); e = e.supertype()
    return o


def url(schema, name):
    try:
        d = DOCU.get_entity_doc(schema, name) or DOCU.get_type_doc(schema, name) or {}
    except Exception:
        d = {}
    return d.get("spec_url", "")


def scan(schema):
    sc = W.schema_by_name(schema)
    E = {e.name(): e for e in sc.entities()}
    prod = [n for n in sorted(E) if "IfcProduct" in anc(E[n])]
    types = [n for n in sorted(E) if "IfcTypeProduct" in anc(E[n])]
    occ_of = {}
    for t in types:
        for a in anc(E[t]):
            o = a[:-4] if a.endswith("Type") else (a[:-5] if a.endswith("Style") else None)
            if o and o in E and o in prod:
                occ_of[t] = o; break
    return E, prod, types, occ_of


import re
RX = re.compile(r"deprecat|Deprecat|compatibilit|non usat")


def storico(d):
    """Testi della 4.3 riusati in IFC 2x3 e 4: le deprecazioni valgono solo da IFC 4.3."""
    d = dict(d)
    for k in ("di", "de"):
        t = d.get(k, "")
        fr = re.split(r"(?<=\.)\s+", t.strip()) if t else []
        keep = [f for f in fr if not RX.search(f) or "IFC 4.3" in f]
        if len(keep) != len(fr):
            keep.append("In IFC 4.3 è deprecato." if k == "di" else "Deprecated in IFC 4.3.")
        d[k] = " ".join(keep)
    for k in ("it", "en"):
        d[k] = re.sub(r",?\s*(deprecat[oa]|deprecated|non usato|not used)\)", ")", d.get(k, ""))
        d[k] = re.sub(r"\s*\(\)", "", d[k])
    return d


def build(key, schema, label, iso, C, V, manca):
    E, prod, types, occ_of = scan(schema)
    q = PS.PsetQto(PSNAME[schema])
    psets = {}

    def ps_for(n):
        out = []
        for p in sorted(q.get_applicable_names(n)):
            if p not in psets:
                t = q.get_by_name(p)
                pr = []
                for x in (t.HasPropertyTemplates or []):
                    m = getattr(x, "PrimaryMeasureType", None) or ""
                    pr.append([x.Name, str(m) if m else ""])
                psets[p] = pr
            out.append(p)
        return out

    def txtc(n, what):
        b = base(n)
        d = C.get(n) or C.get(b)
        if not d or not d.get("di"):
            manca.append(("classe", key, n, what)); d = d or {}
        return storico(d) if key != "4.3" else d

    def vals(cls_for_text, items):
        out = []
        for v in items:
            if v in AUTO:
                en, it, di, de = AUTO[v]
                out.append(dict(v=v, it=it, en=en, di=di, de=de)); continue
            b = base(cls_for_text)
            d = (V.get((b, v)) or V.get((cls_for_text, v))) if b != cls_for_text else V.get((cls_for_text, v))
            if not d or not d.get("di"):
                manca.append(("valore", key, cls_for_text, v)); d = d or {}
            if key != "4.3":
                d = storico(d)
            out.append(dict(v=v, it=d.get("it", ""), en=d.get("en", ""), di=d.get("di", ""), de=d.get("de", "")))
        return out

    classes = []
    tipi = {}
    for t in types:
        o = occ_of.get(t)
        if o:
            tipi.setdefault(o, []).append(t)
    for n in prod:
        e = E[n]
        d = txtc(n, "classe")
        c = OrderedDict(n=n, s=e.supertype().name() if n != "IfcProduct" else "", a=1 if e.is_abstract() else 0,
                        it=d.get("it", ""), en=d.get("en", ""), di=d.get("di", ""), de=d.get("de", ""), u=url(schema, n))
        it_, en_ = enum_of(e)
        if it_:
            c["e"] = en_; c["eu"] = url(schema, en_); c["p"] = vals(n, it_)
        if not e.is_abstract():
            c["ps"] = ps_for(n)
        ty = []
        for t in tipi.get(n, []):
            te = E[t]
            if te.is_abstract() and not enum_of(te)[0]:
                continue
            tv, tn = enum_of(te)
            spec = t[:-4] if t.endswith("Type") else t[:-5]
            o = OrderedDict(n=t, u=url(schema, t))
            if spec != n:  # tipo specifico di una classe generica (IFC 2x3: IfcAirTerminalType di IfcFlowTerminal)
                dd = txtc(spec if spec in C or base(spec) in C else t, "tipo")
                o.update(it=dd.get("it", ""), en=dd.get("en", ""), di=dd.get("di", ""), de=dd.get("de", ""))
            if tv:
                o["e"] = tn; o["eu"] = url(schema, tn)
                if spec != n or not it_:
                    o["p"] = vals(spec, tv)
            o["ps"] = ps_for(t)
            ty.append(o)
        if ty:
            c["ty"] = ty
        classes.append(c)
    return dict(schema=label, iso=iso, version=key, classes=classes, psets=psets)


def main():
    C, V = testi43()
    manca = []
    res = {}
    for key, schema, label, iso in SCHEMI:
        res[key] = build(key, schema, label, iso, C, V, manca)
    if manca:
        seen = set()
        for m in manca:
            k = (m[0], m[2], m[3]) if m[0] == "valore" else (m[0], m[2])
            if k not in seen:
                seen.add(k); print("MANCA", *m)
        print("testi mancanti:", len(seen))
        if "--manca" in sys.argv or len(seen):
            return
    import excel
    for key, d in res.items():
        if key == "4.3":
            old = json.load(open(os.path.join(OUT, "ifc-4.3-map.json"), encoding="utf-8"))
            by = {c["n"]: c for c in d["classes"]}
            for c in old["classes"]:
                for f in ("ps", "ty"):
                    if f in by.get(c["n"], {}):
                        c[f] = by[c["n"]][f]
            old["psets"] = d["psets"]; old["version"] = "4.3"
            d = old
        json.dump(d, open(os.path.join(OUT, "ifc-%s-map.json" % key), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        excel.scrivi(d, os.path.join(OUT, "IFC-%s-library.xlsx" % key))
        print(key, "classi", len(d["classes"]), "pset", len(d["psets"]))


if __name__ == "__main__":
    sys.path.insert(0, H)
    main()
