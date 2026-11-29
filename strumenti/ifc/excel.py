"""Excel delle librerie IFC (usato da schemi.py): fogli Read me, Library, Classes, Types, Property sets."""
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter


def _tab(ws, name, ncol, nrow, widths):
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    t = Table(displayName=name, ref="A1:%s%d" % (get_column_letter(ncol), max(nrow, 1) + 1))
    t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(t)
    ws.freeze_panes = "B2"


def _links(ws, cols):
    for col in cols:
        for cell in ws.iter_cols(min_col=col, max_col=col, min_row=2):
            for c in cell:
                if c.value and str(c.value).startswith("http"):
                    c.hyperlink = c.value; c.style = "Hyperlink"


def scrivi(d, path):
    C = d["classes"]; BY = {c["n"]: c for c in C}
    def chain(n):
        o = []
        while n:
            o.insert(0, n); n = BY[n]["s"]
        return o
    v = d["version"]; doc = lambda c: c.get("u") or (d.get("doc", "") + c["n"] + ".htm")
    rows = []
    for c in C:
        if c["a"]:
            continue
        liv = [a for a in chain(c["n"])[:-1] if a != "IfcProduct"][:4]; liv += [""] * (4 - len(liv))
        dep = c.get("xe", "")
        if c.get("p"):
            for p in c["p"]:
                rows.append(liv + [c["n"], c["en"], c["it"], "", p["v"], p["en"], p["it"], p["de"], p["di"], dep or ("Deprecated value" if p.get("x") else ""), doc(c)])
        tys = [t for t in c.get("ty", []) if t.get("p")]
        for t in tys:
            for p in t["p"]:
                rows.append(liv + [c["n"], t.get("en") or c["en"], t.get("it") or c["it"], t["n"], p["v"], p["en"], p["it"], p["de"], p["di"], dep, t.get("u", "")])
        if not c.get("p") and not tys:
            rows.append(liv + [c["n"], c["en"], c["it"], "", "—", c["en"], c["it"], c["de"], c["di"], dep, doc(c)])
    wb = Workbook(); rd = wb.active; rd.title = "Read me"
    info = [("IFC %s library · BIM News" % v, ""), ("", ""),
            ("What it is", "Every class of the IfcProduct branch of %s (%s), one row per class + PredefinedType, with names and short descriptions in English and Italian, the matching type classes and the applicable property and quantity sets." % (d["schema"], d["iso"])),
            ("Schema", "Read from the EXPRESS schema and the property set templates shipped with IfcOpenShell %s." % _ver()),
            ("Rows in Library", len(rows)), ("Classes", len(C)), ("Property and quantity sets", len(d["psets"])), ("", ""),
            ("Library", "One row per class + PredefinedType. «Type class» is filled when the value belongs to a type (in IFC 2x3 most values sit on the type, e.g. IfcAirTerminalType on IfcFlowTerminal)."),
            ("Classes", "All classes of the branch, abstract ones included, with supertype, hierarchy and type class."),
            ("Types", "Type classes (IfcWallType…) with the occurrence class they define and their property sets."),
            ("Property sets", "One row per property: set, property, measure type, classes it applies to. Only names: the official definitions are in the buildingSMART documentation."),
            ("IfcExportAs / IfcExportType", "IFC 4 and 4.3 only: values ready for the Revit IFC exporter parameters of the same name."),
            ("USERDEFINED", "Write the actual type in the ObjectType attribute of the object (or ElementType of the type)."),
            ("Texts", "Names and descriptions are written by BIM News in plain words; they are not the official definitions."),
            ("Licence of this file", "Free to use. IFC is a buildingSMART International standard; this file is not an official buildingSMART publication."),
            ("Other languages", "Need the descriptions in another language? Ask on LinkedIn: https://www.linkedin.com/in/marco-scigliuolo/"),
            ("Source", "https://bimnews.github.io/manuali/libreria-ifc.html")]
    for r in info:
        rd.append(list(r))
    rd["A1"].font = Font(bold=True, size=14)
    for row in rd.iter_rows(min_row=2):
        row[0].font = Font(bold=True); row[1].alignment = Alignment(wrap_text=True, vertical="top")
    rd.column_dimensions["A"].width = 30; rd.column_dimensions["B"].width = 110
    ws = wb.create_sheet("Library")
    head = ["ID", "Level 1", "Level 2", "Level 3", "Level 4", "IFC class", "Class (EN)", "Class (IT)", "Type class", "PredefinedType", "Name (EN)", "Name (IT)", "Description (EN)", "Description (IT)", "Deprecated", "Documentation"]
    rv = v != "2x3"
    if rv:
        head = head[:15] + ["IfcExportAs", "IfcExportType"] + head[15:]
    ws.append(head)
    for i, r in enumerate(rows, 1):
        if rv:
            r = r[:14] + [r[4], "" if r[8] == "—" else r[8]] + r[14:]
        ws.append(["IFC-%04d" % i] + r)
    _tab(ws, "Library", len(head), len(rows), [10, 22, 26, 28, 26, 30, 28, 30, 28, 26, 30, 30, 60, 60, 28] + ([30, 22] if rv else []) + [50]); _links(ws, [len(head)])
    wc = wb.create_sheet("Classes")
    hc = ["IFC class", "Class (EN)", "Class (IT)", "Supertype", "Hierarchy", "Abstract", "PredefinedType enumeration", "Type class", "Property sets", "Description (EN)", "Description (IT)", "Documentation"]
    wc.append(hc)
    for c in C:
        wc.append([c["n"], c["en"], c["it"], c["s"], " > ".join(chain(c["n"])), "Yes" if c["a"] else "No", c.get("e", ""), ", ".join(t["n"] for t in c.get("ty", [])), ", ".join(c.get("ps", [])), c["de"], c["di"], doc(c)])
    _tab(wc, "Classes", len(hc), len(C), [34, 30, 30, 28, 70, 9, 32, 34, 60, 60, 60, 50]); _links(wc, [12])
    wt = wb.create_sheet("Types")
    ht = ["Type class", "Occurrence class", "PredefinedType enumeration", "Values", "Property sets", "Documentation"]
    wt.append(ht); nt = 0
    for c in C:
        for t in c.get("ty", []):
            wt.append([t["n"], c["n"], t.get("e", c.get("e", "")), len(t.get("p", c.get("p", []))), ", ".join(t.get("ps", [])), t.get("u", "")]); nt += 1
    _tab(wt, "Types", len(ht), nt, [34, 30, 32, 8, 90, 50]); _links(wt, [6])
    wp = wb.create_sheet("Property sets")
    hp = ["Set", "Kind", "Property", "Measure type", "Applies to"]
    wp.append(hp); use = {}
    for c in C:
        for p in c.get("ps", []):
            use.setdefault(p, []).append(c["n"])
        for t in c.get("ty", []):
            for p in t.get("ps", []):
                use.setdefault(p, []).append(t["n"])
    n = 0
    for s in sorted(d["psets"]):
        for pr, m in d["psets"][s] or [["", ""]]:
            wp.append([s, "Quantity set" if s.startswith("Qto_") else "Property set", pr, m, ", ".join(sorted(set(use.get(s, []))))]); n += 1
    _tab(wp, "Psets", len(hp), n, [40, 14, 40, 28, 100])
    wb.properties.creator = "BIM News"; wb.properties.title = "IFC %s library" % v
    wb.save(path)


def _ver():
    import ifcopenshell
    return ifcopenshell.version
