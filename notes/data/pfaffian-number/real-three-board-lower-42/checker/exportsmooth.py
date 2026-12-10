from staging import *
cases,rawrefs,answers,coll = references()
with open('smooth.in','w')as out:
 print(len(X),file=out)
 for i,x in X.items():print(i,*x,file=out)
 print(len(cases),file=out)
 for k,h,e in cases:print(k,*h,*e,file=out)
 rows=json.loads(Path('binaryrem.json').read_text());print(len(rows),file=out)
 for row in rows:print(*row,file=out)
