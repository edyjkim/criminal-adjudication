# Unit 4 = Parts A-B (data_u4a.py) + Parts C-D (data_u4b.py); overview from C-D, which covers the whole unit.
import runpy as _r, os as _o
_d = _o.path.dirname(_o.path.abspath(__file__))
_a = _r.run_path(_o.path.join(_d, "data_u4a.py")); _b = _r.run_path(_o.path.join(_d, "data_u4b.py"))
B = {**_a["B"], **_b["B"]}
ITEMS = {g: list(_a["ITEMS"].get(g, [])) + list(_b["ITEMS"].get(g, [])) for g in dict.fromkeys(list(_a["ITEMS"]) + list(_b["ITEMS"]))}
SYN_ADD = list(_a.get("SYN_ADD") or []) + list(_b.get("SYN_ADD") or [])
OVERVIEW = _b.get("OVERVIEW")
