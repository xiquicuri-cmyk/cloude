import json, subprocess, sys
C = sys.argv[1]
def check(t, fix=False):
    a=[sys.executable,"-I",C]+(["--fix"] if fix else ["--json"])+["-"]
    r=subprocess.run(a,input=t,capture_output=True,text=True)
    return r.stdout if fix else json.loads(r.stdout)["findings"]
def fmt(fs): return " | ".join(f'{f["severity"]}:{f["text"]}→{f.get("suggestion") or "-"}' for f in fs) or "— لا شيء"
base="انا ذهبت الى البيت لاكن هاذا شئ"
print("الأصل:", fmt(check(base)))
inv={"ZWSP U+200B":"​","ZWNJ U+200C":"‌","ZWJ U+200D":"‍","LRM U+200E":"‎","RLM U+200F":"‏","ALM U+061C":"؜","WJ U+2060":"⁠","BOM U+FEFF":"﻿","SHY U+00AD":"­"}
for n,ch in inv.items():
    t=" ".join(w[0]+ch+w[1:] for w in base.split())
    fs=check(t); fx=check(t,True).split("\n")[0]
    print(f"[{n}]", fmt(fs), "|| fix يشيل الحرف؟", ch not in fx)
for t in ["انـــا ذهبت","ذهبت الـــى البيت","لاكـــن","هـــاذا","شـــئ","إسـتخدام"]:
    print("[تطويل]", t, "=>", fmt(check(t)), "|| fix:", check(t,True).split("\n")[0])
pres="ﺍﻧﺎ ﺫﻫﺒﺖ ﺍﻟﻰ ﺍﻟﺒﻴﺖ ﻻﻛﻦ"  # presentation forms
print("[أشكال PDF]", pres, "=>", fmt(check(pres)))
import unicodedata
print("   بعد NFKC:", unicodedata.normalize("NFKC",pres), "=>", fmt(check(unicodedata.normalize("NFKC",pres))))
for t in ["اَنا ذهبت","ذهبت اِلى البيت","لاَكِن","هَاذَا","شَئ"]:
    print("[تشكيل]", t, "=>", fmt(check(t)))
for t in ["﴿انا ذهبت الى البيت لاكن﴾","<!-- arabic-check: off -->\nانا ذهبت الى البيت\n\nلاكن هاذا","`انا ذهبت الى`","```\nانا ذهبت الى\n```","---\ntitle: x\n---\nانا", "انا ذهبت الى"]:
    print("[تخطي]", repr(t)[:60], "=>", fmt(check(t)))
