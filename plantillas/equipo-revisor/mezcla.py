import sys,os,random,json,subprocess as sp
# mezcla.py <ejercicio> <semilla> hum1 hum2 ...   -> p_<ej>/NN.jpg y clave/<ej>.json
ej,sem,*hum=sys.argv[1:]; out=f'p_{ej}'; os.makedirs(out,exist_ok=True); [os.remove(f'{out}/{f}') for f in os.listdir(out)]
L=[('ia',f'{ej.split("-")[0]}/{f}') for f in sorted(os.listdir(ej.split('-')[0])) if f.startswith('s-')]+[('hu',h) for h in hum]
random.seed(int(sem)); random.shuffle(L); k={}
for i,(t,f) in enumerate(L,1):
    sp.run(['convert',f,'-strip','-resize','1100x','-quality','85',f'{out}/{i:02d}.jpg'],check=True); k[f'{i:02d}']=[t,f]
json.dump(k,open(f'clave/{ej}.json','w'),indent=0); print(len(L))
