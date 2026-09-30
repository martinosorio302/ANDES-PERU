#!/usr/bin/env python3
import urllib.request, sys
BASE="https://mja-andes-peru-andes-peru.vercel.app"
tests=[
 ("diploma","/v/AP-2023-DIP-DDBF9668","AP-2023-DIP-DDBF9668"),
 ("firma_1","/f/AP-SIG-MTZM-DDBF9668","AP-SIG-MTZM-DDBF9668"),
 ("firma_2","/f/AP-SIG-JECT-DDBF9668","AP-SIG-JECT-DDBF9668"),
 ("verificador","/verificar","Verificación de"),
]
ok=True
for label,path,needle in tests:
    try:
        with urllib.request.urlopen(BASE+path,timeout=20) as r:
            body=r.read().decode("utf-8","replace")
            passed=(r.status==200 and needle in body)
            print(label,r.status,"PASS" if passed else "FAIL")
            ok &= passed
    except Exception as e:
        print(label,"ERROR",e); ok=False
sys.exit(0 if ok else 1)
