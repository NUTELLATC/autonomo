"""Palabras de la narracion: junta los numeros partidos (750 .000 -> 750,000) y corrige el texto con el guion."""
import re,unicodedata,difflib
norm=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isalnum())
def junta(W):
    R=[]
    for w in W:
        if R and re.match(r'[.,]\d',w[0]) and R[-1][0][-1].isdigit(): R[-1]=[R[-1][0]+','+w[0][1:],R[-1][1],w[2]]
        else: R.append(list(w))
    return R
def corrige(W,guion):
    W=junta(W); G=guion.split(); a,b=[norm(w[0]) for w in W],[norm(x) for x in G]; AV=[]
    for o,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if o=='equal' or (o=='replace' and j-i==l-k):
            for x,y in zip(range(i,j),range(k,l)): W[x][0]=G[y]
        elif cuenta(a[i:j])!=cuenta(b[k:l]): AV.append([a[i:j],b[k:l]])   # la voz y el guion no coinciden: lo mira una persona
    return W,AV
U=dict(zip('cero dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciseis diecisiete dieciocho diecinueve veinte veintiuno veintidos veintitres veinticuatro veinticinco veintiseis veintisiete veintiocho veintinueve treinta cuarenta cincuenta sesenta setenta ochenta noventa cien ciento'.split(),[0,*range(2,30),30,40,50,60,70,80,90,100,100]))
for r,n in zip('dosc tresc cuatroc quin seisc setec ochoc novec'.split(),range(2,10)):
    for g in 'oa': U[f'{r}ient{g}s']=n*100
def cuenta(L):
    """Pasa los numeros a cifras para comparar: 'setecientas cincuenta mil', '750 mil' y '750000' son lo mismo."""
    R=[];i=0; vale=lambda w:int(w) if w.isdigit() else U.get(w)
    while i<len(L):
        if vale(L[i]) is None and L[i] not in('mil',): R.append(L[i]); i+=1; continue
        tot=par=0; ini=True
        while i<len(L):
            w=L[i]
            if w=='mil': tot+=(par or 1)*1000; par=0
            elif vale(w) is not None and (ini or L[i-1]=='mil' or L[i-1]=='y' or par%100==0 and par and vale(w)<100): par+=vale(w)
            elif w=='y' and i+1<len(L) and vale(L[i+1]) is not None and 20<par%100<100 and par%10==0 and vale(L[i+1])<10: pass
            else: break
            ini=False; i+=1
        R.append(str(tot+par))
    return R
