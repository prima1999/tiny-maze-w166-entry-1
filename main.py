import os
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(I)[0];L=open(I+'/'+n).read().splitlines()
t=int(L[0]);p=1;a=[]
for _ in[0]*t:
 R,C=map(int,L[p].split());p+=1;g=''.join(L[p:p+R]);p+=R
 s=g.find('S');e=g.find('E');q=[s];v={s:0}
 for x in q:
  if x==e:break
  for y in x-1,x+1,x-C,x+C:
   if 0<=y<len(g) and y not in v and g[y]!='#' and (y//C==x//C or abs(y-x)==C):v[y]=v[x]+1;q.append(y)
 a+=[v.get(e,-1)]
print(*a,sep='\n',file=open(O+'/'+n,'w'))

