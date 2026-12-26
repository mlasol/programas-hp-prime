# ese.py (ESEE)
_AW=' COSTE VARIABLE = '
_AV=' COSTE FIJO = '
_AU='Precio CO2 EUR/t (0=no)'
_AT='Coste ENS EUR/MWh (n=no)'
_AS='N. puntos'
_AR=' (interrumpido)'
_AQ=' <= p <= '
_AP='Cambios en p = '
_AO='Desde hasta'
_AN='Dato a variar'
_AM='N. periodos'
_AL='Ir al dato n: '
_AK=' Entero entre '
_AJ=' COSTE TOTAL = '
_AI='Tecn '
_AH='N. tecnologias'
_AG='Embalse '
_AF='unico'
_AE=' MW  E = '
_AD='co2'
_AC='ensl'
_AB='res'
_AA=' = 0'
_A9=' - '
_A8='cst'
_A7='off'
_A6='lam'
_A5='pi'
_A4=' EUR'
_A3='Qj'
_A2='nd'
_A1=' + '
_A0='nn'
_z='nm'
_y='fmin'
_x='fmax'
_w='ok'
_v='mu'
_u='ens'
_t='nt'
_s='X'
_r='E'
_q='V'
_p='R'
_o='T'
_n='w'
_m='c'
_l='*'
_k='0'
_j=')'
_i='S'
_h='t'
_g='pre'
_f=': '
_e='e'
_d=False
_c='+'
_b='alt'
_a='a'
_Z='H'
_Y=True
_X='mn'
_W='J'
_V='x'
_U='m'
_T='D'
_S='co'
_R='1'
_Q='int'
_P='b'
_O='-'
_N='h'
_M=1.
_L='N'
_K='L'
_J=' = '
_I=.0
_H='ej'
_G=' '
_F='p'
_E='k'
_D=None
_C='n'
_B='hi'
_A='lo'
INF=1e30
DBG=[0]
def fm(v,dg=6):
	if v is _D:return _C
	if abs(v)<1e-09:return _k
	v=float('%.8g'%v);r=round(v)
	if abs(v-r)<1e-07*max(1,abs(v)):return str(int(r))
	a=abs(v)
	if a>=1e6 or a<.001:return'%.4e'%v
	return('%.'+str(dg)+'g')%v
def fr(v):
	for d in range(1,100):
		e=round(v*d)
		if abs(v*d-e)<1e-07:
			if d==1:return str(int(e))
			return str(int(e))+'/'+str(d)
	return fm(v,5)
def sg(v,txt):
	if abs(v-1)<1e-12:return _A1+txt
	if abs(v+1)<1e-12:return _A9+txt
	if v<0:return _A9+fr(-v)+_l+txt
	return _A1+fr(v)+_l+txt
SIL=[0]
def out(s=''):SIL[0]or print(s)
def lu(M):
	n=len(M);p=list(range(n))
	for k in range(n):
		b=k;m=abs(M[k][k])
		for i in range(k+1,n):
			if abs(M[i][k])>m:m=abs(M[i][k]);b=i
		if m<1e-13:raise ZeroDivisionError
		if b!=k:M[k],M[b]=M[b],M[k];p[k],p[b]=p[b],p[k]
		rk=M[k];pv=rk[k]
		for i in range(k+1,n):
			ri=M[i];f=ri[k]/pv;ri[k]=f
			if f!=0:
				for j in range(k+1,n):ri[j]-=f*rk[j]
	return p
def lus(M,p,b):
	n=len(M);x=[b[p[i]]for i in range(n)]
	for i in range(n):
		r=M[i];s=x[i]
		for j in range(i):s-=r[j]*x[j]
		x[i]=s
	for i in range(n-1,-1,-1):
		r=M[i];s=x[i]
		for j in range(i+1,n):s-=r[j]*x[j]
		x[i]=s/r[i]
	return x
def solve(M,b):M=[r[:]for r in M];p=lu(M);return lus(M,p,b)
def inv(M):n=len(M);A=[r[:]for r in M];p=lu(A);cols=[lus(A,p,[_M if i==j else _I for i in range(n)])for j in range(n)];return[[cols[j][i]for j in range(n)]for i in range(n)]
class Mod:
	def __init__(s):s.v=[];s.r=[];s.ix={}
	def var(s,n,lo=_I,hi=INF,a=_I,b=_I,c=_I,w=_M,mn=_v,grp=''):s.ix[n]=len(s.v);s.v.append({_C:n,_A:lo,_B:hi,_a:a,_P:b,_m:c,_n:w,_X:mn,'g':grp});return len(s.v)-1
	def con(s,n,co,lo,hi,m,ds=1,kind=''):s.r.append({_C:n,_S:co,_A:lo,_B:hi,_U:m,'ds':ds,_E:kind});return len(s.r)-1
def build(M):
	n=len(M.v);H=[2*v[_a]*v[_n]for v in M.v];c=[v[_P]*v[_n]for v in M.v];A=[];b=[];ea=[];G=[];h=[];ga=[]
	for i in range(n):
		v=M.v[i]
		if v[_A]==v[_B]:A.append({i:_M});b.append(v[_A]);ea.append(('vf',i));continue
		if v[_B]<INF/2:G.append({i:_M});h.append(v[_B]);ga.append(('vu',i))
		if v[_A]>-INF/2:G.append({i:-_M});h.append(-v[_A]);ga.append(('vl',i))
	for k in range(len(M.r)):
		r=M.r[k]
		if r[_A]==r[_B]:A.append(r[_S]);b.append(r[_A]);ea.append(('r',k));continue
		if r[_B]<INF/2:G.append(r[_S]);h.append(r[_B]);ga.append(('ru',k))
		if r[_A]>-INF/2:G.append(dict([(j,-x)for(j,x)in r[_S].items()]));h.append(-r[_A]);ga.append(('rl',k))
	return H,c,A,b,G,h,ea,ga
def dot(row,x):
	s=_I
	for(j,v)in row.items():s+=v*x[j]
	return s
def ipm(H,c,A,b,G,h,n):
	me=len(A);mi=len(G);x=[_I]*n;y=[_I]*me;s=[max(h[k]-dot(G[k],x),_M)for k in range(mi)];z=[_M]*mi;sc=_M
	for v in c+b+h:
		if abs(v)>sc and abs(v)<INF/2:sc=abs(v)
	for it in range(150):
		rd=[H[i]*x[i]+c[i]for i in range(n)]
		for e in range(me):
			for(j,v)in A[e].items():rd[j]+=v*y[e]
		for k in range(mi):
			for(j,v)in G[k].items():rd[j]+=v*z[k]
		rp=[dot(A[e],x)-b[e]for e in range(me)];ri=[dot(G[k],x)+s[k]-h[k]for k in range(mi)];mu=sum([s[k]*z[k]for k in range(mi)])/mi if mi else _I;er=_I
		for v in rd+rp+ri:
			if abs(v)>er:er=abs(v)
		if DBG[0]:print(it,er,mu)
		if er<1e-10*sc and mu<1e-11*sc:break
		N=n+me;K=[[_I]*N for i in range(N)]
		for i in range(n):K[i][i]=H[i]+1e-09
		for k in range(mi):
			d=z[k]/s[k];it2=list(G[k].items())
			for(j1,v1)in it2:
				for(j2,v2)in it2:K[j1][j2]+=d*v1*v2
		for e in range(me):
			for(j,v)in A[e].items():K[j][n+e]+=v;K[n+e][j]+=v
			K[n+e][n+e]=-1e-09
		p=lu(K);sig=.1 if it<100 else .5;rhs=[-v for v in rd]+[-v for v in rp];rc=[s[k]*z[k]-sig*mu for k in range(mi)]
		for k in range(mi):
			t=(-rc[k]+z[k]*ri[k])/s[k]
			for(j,v)in G[k].items():rhs[j]-=v*t
		sol=lus(K,p,rhs);dx=sol[:n];dy=sol[n:];ds=[-ri[k]-dot(G[k],dx)for k in range(mi)];dz=[(-rc[k]-z[k]*ds[k])/s[k]for k in range(mi)];a=_M
		for k in range(mi):
			if ds[k]<0:a=min(a,-s[k]/ds[k])
			if dz[k]<0:a=min(a,-z[k]/dz[k])
		a*=.95;x=[x[i]+a*dx[i]for i in range(n)];y=[y[e]+a*dy[e]for e in range(me)];s=[s[k]+a*ds[k]for k in range(mi)];z=[z[k]+a*dz[k]for k in range(mi)]
	return x,y,s,z,sc
def polish(H,c,A,b,G,h,n,act):
	me=len(A);na=len(act);N=n+me+na;K=[[_I]*N for i in range(N)];r=[_I]*N
	for i in range(n):K[i][i]=H[i];r[i]=-c[i]
	for e in range(me):
		for(j,v)in A[e].items():K[j][n+e]+=v;K[n+e][j]+=v
		r[n+e]=b[e]
	for q in range(na):
		k=act[q]
		for(j,v)in G[k].items():K[j][n+me+q]+=v;K[n+me+q][j]+=v
		r[n+me+q]=h[k]
	sol=solve(K,r);return sol[:n],sol[n:n+me],sol[n+me:]
def optimize(M):
	H,c,A,b,G,h,ea,ga=build(M);n=len(M.v);mi=len(G);x,y,s,z,sc=ipm(H,c,A,b,G,h,n);s=[h[k]-dot(G[k],x)for k in range(mi)];ap=[k for k in range(mi)if abs(s[k])<1e-05*(1+abs(h[k]))];ap.sort(key=lambda k:-z[k]);res=_D;unico=_Y;orders=[ap[r:]+ap[:r]for r in range(max(1,len(ap)))]+[ap[::-1]];seen=[];alt=[]
	for od in orders:
		B=[]
		for k in od:
			try:polish(H,c,A,b,G,h,n,B+[k]);B.append(k)
			except ZeroDivisionError:0
		Bs=sorted(B)
		if Bs in seen:continue
		seen.append(Bs)
		try:xx,yy,zz=polish(H,c,A,b,G,h,n,B)
		except ZeroDivisionError:unico=_d;continue
		ok=_Y
		for q in range(len(B)):
			if zz[q]<-1e-07*sc:ok=_d
		for k in range(mi):
			if dot(G[k],xx)>h[k]+1e-06*(1+abs(h[k])):ok=_d
		if ok:
			z2=[_I]*mi
			for q in range(len(B)):z2[B[q]]=max(_I,zz[q])
			if res is _D:res=xx,yy,z2
			else:alt.append((xx,yy,z2))
	if res is _D:unico=_d;res=x,y,[max(_I,v)for v in z]
	xx,yy,zz=res;S={_V:xx,'y':yy,'z':zz,'ea':ea,'ga':ga,'G':G,_N:h,'A':A,_P:b,_AF:unico,_b:alt};S[_w]=feas(M,S);return S
def feas(M,S):
	x=S[_V]
	for e in range(len(S['A'])):
		if abs(dot(S['A'][e],x)-S[_P][e])>1e-05*(1+abs(S[_P][e])):return _d
	for k in range(len(S['G'])):
		if dot(S['G'][k],x)>S[_N][k]+1e-05*(1+abs(S[_N][k])):return _d
	return _Y
def mults(M,S):
	md={};eqn=[]
	for e in range(len(S['ea'])):
		t,i=S['ea'][e];yv=S['y'][e]
		if t=='r':r=M.r[i];md[r[_U]]=-yv if r['ds']<0 else yv;eqn.append(r[_U])
		else:v=M.v[i];md[v[_X]+'f_'+v[_C]]=yv;eqn.append(v[_X]+'f_'+v[_C])
	for k in range(len(S['ga'])):
		t,i=S['ga'][k];zv=S['z'][k]
		if t=='vu':md[M.v[i][_X]+'+_'+M.v[i][_C]]=zv
		elif t=='vl':md[M.v[i][_X]+'-_'+M.v[i][_C]]=zv
		elif t=='ru':md[mn(M.r[i],_c)]=zv
		else:md[mn(M.r[i],_O)]=zv
	S['ineq']=[k for k in md.keys()if k not in eqn];return md
def mn(r,sd):
	if r[_A]>-INF/2 and r[_B]<INF/2 and r[_A]!=r[_B]:return r[_U]+sd
	return r[_U]
def netmats(Nn,sl,lines):
	L=len(lines);T=[[_I]*Nn for k in range(L)];B=[[_I]*Nn for k in range(Nn)]
	for k in range(L):i,j,y=lines[k][0]-1,lines[k][1]-1,lines[k][2];T[k][i]+=y;T[k][j]-=y;B[i][i]+=y;B[j][j]+=y;B[i][j]-=y;B[j][i]-=y
	idx=[i for i in range(Nn)if i!=sl-1];Br=[[B[i][j]for j in idx]for i in idx];Bi=inv(Br);Qt=[[_I]*Nn for k in range(L)]
	for k in range(L):
		for a in range(len(idx)):
			s=_I
			for b2 in range(len(idx)):s+=T[k][idx[b2]]*Bi[b2][a]
			Qt[k][idx[a]]=s
	return T,B,Br,Bi,Qt
def pmat(nm,M,fn=fr):
	out(nm+' =')
	for r in M:out('  [ '+'  '.join([fn(v)for v in r])+' ]')
def pn(D,j):return D['pn'][j]if D[_W]>1 else''
def model(D):
	B='eps';M=Mod();J=D[_W];h=D[_N];Nn=D[_L];M.node={};M.per={};vv={}
	for j in range(J):
		for g in range(len(D[_o])):t=D[_o][g];n='P'+str(g+1)+pn(D,j);i=M.var(n,t[_A][j],t[_B][j],t[_a],t[_P],t[_m],h[j],_v,_o);M.node[i]=t[_A2],1-t[_E];M.per[i]=j;vv['P',g,j]=i
		for q in range(len(D[_Z])):t=D[_Z][q];n='PH'+str(q+1)+pn(D,j);i=M.var(n,t[_A],t[_B],0,0,0,h[j],_v,_Z);M.node[i]=t[_A2],1;M.per[i]=j;vv[_Z,q,j]=i
		for q in range(len(D['P'])):t=D['P'][q];n='DH'+str(q+1)+pn(D,j);i=M.var(n,t[_A],t[_B],0,0,0,h[j],_v,'B');M.node[i]=t[_A2],-1;M.per[i]=j;vv['B',q,j]=i
		for q in range(len(D[_i])):t=D[_i][q];i=M.var('GEN'+str(q+1)+pn(D,j),0,t['gm'],0,0,0,h[j],_v,'G');M.node[i]=t[_A2],1;M.per[i]=j;vv['G',q,j]=i;i=M.var('CON'+str(q+1)+pn(D,j),0,t['cm'],0,0,0,h[j],_v,'C');M.node[i]=t[_A2],-1;M.per[i]=j;vv['C',q,j]=i
		for r in range(len(D[_p])):
			t=D[_p][r]
			if t['sp']:i=M.var('SP'+str(r+1)+pn(D,j),0,INF,0,0,0,h[j],'del','SP');M.per[i]=j;vv['SP',r,j]=i
			if(j<J-1 or t['vf']is _D)and not ag(t,J):i=M.var(_q+str(r+1)+pn(D,j),t['vmin'],t['vmax'],0,-t[_n]*(j==J-1),0,1,B,_q);M.per[i]=j;vv[_q,r,j]=i
		for q in range(len(D[_i])):
			t=D[_i][q]
			if j<J-1 or t['ef']is _D:i=M.var(_r+str(q+1)+pn(D,j),t['emin'],t['emax'],0,0,0,1,B,_r);M.per[i]=j;vv[_r,q,j]=i
	M.vv=vv;M.bal=[]
	for j in range(J):
		co={}
		for i in range(len(M.v)):
			if i in M.node and M.per[i]==j:co[i]=float(M.node[i][1])
		dt=sum([D[_T][nd][j]for nd in range(Nn)]);M.bal.append(M.con('Balance '+(D['pn'][j]if J>1 else''),co,dt,dt,_A6+pn(D,j),-1,'bal'))
	M.fl={}
	if Nn>1:
		for j in range(J):
			Qt=D[_A3][j]
			for k in range(len(D[_K])):
				ln=D[_K][k]
				if ln[_x]is _D and ln[_y]is _D or(k,j)in D[_A7]:continue
				co={};cst=_I
				for i in range(len(M.v)):
					if i in M.node and M.per[i]==j:
						q=Qt[k][M.node[i][0]-1]*M.node[i][1]
						if abs(q)>1e-12:co[i]=q
				for nd in range(Nn):cst-=Qt[k][nd]*D[_T][nd][j]
				hi=INF if ln[_x]is _D else ln[_x]-cst;lo=-INF if ln[_y]is _D else ln[_y]-cst;M.fl[k,j]=M.con('Flujo '+ln[_z]+pn(D,j),co,lo,hi,'sig'+ln[_z]+pn(D,j),1,'fl');M.r[-1][_A8]=cst
	M.res={}
	for r in range(len(D[_p])):
		t=D[_p][r];A=ag(t,J);cA={};rA=t['v0']-t['vf']if A else 0
		for j in range(J):
			co={};rhs=t['r'][j]*h[j]
			if(_q,r,j)in vv:co[vv[_q,r,j]]=_M
			elif not A:rhs-=t['vf']
			if j==0 and not A:rhs+=t['v0']
			elif(_q,r,j-1)in vv:co[vv[_q,r,j-1]]=-_M
			for q in range(len(D[_Z])):
				u=D[_Z][q]
				if u[_AB]==r:
					co[vv[_Z,q,j]]=co.get(vv[_Z,q,j],0)+u[_e]*h[j];rhs-=u['k0']*h[j];c=u[_m]*h[j]/2
					if c:
						for(jj,w)in((j,t['vf']),(j-1,t['v0'])):
							if(_q,r,jj)in vv:co[vv[_q,r,jj]]-=c
							else:rhs+=c*w
				if u['to']==r:co[vv[_Z,q,j]]=co.get(vv[_Z,q,j],0)-u[_e]*h[j];rhs+=u['k0']*h[j]
			for q in range(len(D['P'])):
				u=D['P'][q]
				if u['to']==r:co[vv['B',q,j]]=co.get(vv['B',q,j],0)-u[_e]*h[j]
				if u['fr']==r:co[vv['B',q,j]]=co.get(vv['B',q,j],0)+u[_e]*h[j]
			if('SP',r,j)in vv:co[vv['SP',r,j]]=h[j]
			for r2 in range(len(D[_p])):
				if D[_p][r2]['dn']==r and('SP',r2,j)in vv:co[vv['SP',r2,j]]=-h[j]
			gm='gam'+(str(r+1)if len(D[_p])>1 else'')
			if A:
				for i in co:cA[i]=cA.get(i,0)+co[i]
				rA+=rhs
				if j==J-1:
					k=M.con(_AG+str(r+1)+' (dia)',cA,rA,rA,gm,1,_AB)
					for jj in range(J):M.res[r,jj]=k
			else:M.res[r,j]=M.con(_AG+str(r+1)+_G+pn(D,j),co,rhs,rhs,gm+pn(D,j),1,_AB)
	for q in range(len(D[_i])):
		t=D[_i][q]
		for j in range(J):
			co={};rhs=_I
			if(_r,q,j)in vv:co[vv[_r,q,j]]=_M
			else:rhs-=t['ef']
			if j==0:rhs+=t['e0']
			elif(_r,q,j-1)in vv:co[vv[_r,q,j-1]]=-_M
			co[vv['G',q,j]]=h[j]/t['ed'];co[vv['C',q,j]]=-h[j]*t['ec'];M.res[_P,q,j]=M.con('Bateria '+str(q+1)+_G+pn(D,j),co,rhs,rhs,'bet'+str(q+1)+pn(D,j),1,'bat')
	M.Dd=D
	for k in range(len(D[_s])):co,op,rhs=parse(D[_s][k],M);lo=rhs if op in('=','>=')else-INF;hi=rhs if op in('=','<=')else INF;M.con('Extra '+str(k+1)+_f+D[_s][k],co,lo,hi,'rho'+str(k+1),1,_V);M.r[-1]['dp']=M.dpar
	return M
def ag(t,J):return J>1 and'hc'not in t and t['vmin']<-INF/2 and t['vmax']>INF/2 and t['vf']is not _D
def num(s):
	s=s.strip()
	if s=='':return _M
	v=_M
	for p in s.split(_l):
		if'/'in p:
			a=p.split('/');w=float(a[0])if a[0]else _M
			for d in a[1:]:w/=float(d)
			v*=w
		else:v*=float(p)
	return v
def side(s,M):
	s=s.replace(_G,'').upper();t=''
	for k in range(len(s)):
		ch=s[k]
		if ch==_O and k>0 and s[k-1]not in'E*/+':t+='+-'
		elif ch==_O and k>0 and s[k-1]==_r and(k<2 or not s[k-2].isdigit()):t+='+-'
		else:t+=ch
	co={};cst=_I;up={}
	for v in M.v:up[v[_C].upper()]=M.ix[v[_C]]
	for term in t.split(_c):
		if term=='':continue
		sgn=_M
		while term.startswith(_O):sgn=-sgn;term=term[1:]
		parts=term.split(_l);nm=_D;cf=[]
		for p in parts:
			if p in up:nm=p
			else:cf.append(p)
		dn=_D
		if nm is _D:
			for p in cf:
				if p.startswith(_T)and len(p)>1 and p[1]in'0123456789T':dn=p
			if dn is not _D:cf.remove(dn)
		val=sgn*num(_l.join(cf))if cf else sgn
		if dn is not _D:
			DD=M.Dd;pp=dn[1:];jj=0
			if DD[_W]>1:jj=DD['pn'].index(pp[-1]);pp=pp[:-1]
			elif pp[-1]=='A'and len(pp)>1:pp=pp[:-1]
			nds=range(DD[_L])if pp==_o else[int(pp)-1]
			for nd in nds:cst+=val*DD[_T][nd][jj];M.dpar[nd,jj]=M.dpar.get((nd,jj),0)+val
		elif nm is _D:cst+=val
		else:co[up[nm]]=co.get(up[nm],0)+val
	return co,cst
def ex(s):
	while'('in s:
		j=s.index(_j);i=s.rindex('(',0,j);k=i
		if k and s[k-1]==_l:
			k-=1
			while k and(s[k-1].isdigit()or s[k-1]in'./*'):k-=1
		pre=s[k:i];e=j+1
		while e<len(s)and s[e]in'*/':
			e+=1
			while e<len(s)and(s[e].isdigit()or s[e]=='.'):e+=1
		po=s[j+1:e];neg=k and s[k-1]==_O
		if neg:k-=1
		r='';tm='';sg=1
		for c in s[i+1:j]+_c:
			if c in'+-'and tm[-1:]not in('',_l,'/',_r):r+=(_O if sg*(1-2*neg)<0 else _c)+pre+(_R+po+_l if po else'')+tm;tm='';sg=1-2*(c==_O)
			elif c==_O and tm=='':sg=-sg
			elif c!=_c or tm:tm+=c
		s=s[:k]+r+s[e:]
	return s
def parse(txt,M):
	u=txt.replace(_G,'')+_G;t='';w=0
	for i in range(len(u)-1):
		c=u[i]
		if c.isalpha()and t and not w and(t[-1].isdigit()or t[-1]=='.')and not(c in'eE'and(u[i+1].isdigit()or u[i+1]in'+-')):t+=_l
		if c.isalpha():w=1
		elif not c.isdigit():w=0
		t+=c
	txt=ex(t.replace('[','').replace(']','').upper())
	for op in('<=','>=','='):
		if op in txt:
			a,b=txt.split(op);M.dpar={};c1,k1=side(a,M)
			for kk in M.dpar:M.dpar[kk]=-M.dpar[kk]
			c2,k2=side(b,M)
			for(j,v)in c2.items():c1[j]=c1.get(j,0)-v
			return c1,op,k2-k1
	raise ValueError('falta <=, >= o =')
PAUSA=[_Y]
def pausa():
	if PAUSA[0]and not SIL[0]:
		try:a=input('Enter=seguir s=menu')
		except EOFError:raise Quit()
		if a.strip().lower()in('s',_V):raise KeyboardInterrupt
def rtxt(M,co):
	s=''
	for j in sorted(co.keys()):s+=sg(co[j],M.v[j][_C])
	s=s.strip()
	if s.startswith('+ '):s=s[2:]
	return s
def ftxt(v):w=v[_n];t=fm(v[_m])+sg(v[_P],v[_C])+sg(v[_a],v[_C]+'^2');return fm(w)+'*('+t+_j if w!=1 else t
def lims(v,a,b,ms):A=' <= ';return(a+A if v[_A]>-INF/2 else'')+v[_C]+(A+b if v[_B]<INF/2 else'')+'  :'+','.join([m for(m,c)in zip(ms,(v[_A]>-INF/2,v[_B]<INF/2))if c])
def p_form(M):
	D=M.Dd;out('=== 1) PLANTEAMIENTO ===\nmin '+_A1.join([(fm(v[_n])+_l if v[_n]!=1 else'')+'F('+v[_C]+_j for v in M.v if v[_a]or v[_P]or v[_m]])+'\ns.a.')
	for r in M.r:
		k=r[_E];m=r[_U];e=rtxt(M,r[_S])
		if k=='bal':e+=_J+_A1.join([_T+str(n+1)+m[3:]for n in range(D[_L])])
		elif k=='fl':
			x=r[_C][6:];j=M.per[list(r[_S])[0]];q=D[_A3][j][[L[_z]for L in D[_K]].index(x[:2])];e=''
			for n in range(D[_L]):
				if abs(q[n])>1e-12:g=_A1.join([(_O if M.node[i][1]<0 else'')+M.v[i][_C]for i in M.node if M.node[i][0]==n+1 and M.per[i]==j]);e+=sg(q[n],'('+(g+_A9 if g else _O)+_T+str(n+1)+x[2:]+_j)
			e=lims({_A:r[_A],_B:r[_B],_C:e[3:]if e[1]==_c else e},'Fmin'+x,'Fmax'+x,[mn(r,_O),mn(r,_c)]);m=''
		elif r[_A]==r[_B]:e+=_J+fm(r[_A])
		else:e=lims({_A:r[_A],_B:r[_B],_C:e},fm(r[_A]),fm(r[_B]),[mn(r,_O),mn(r,_c)]);m=''
		out(_G+e+(' :'+m if m else''))
	for v in M.v:
		if v[_A]>-INF/2 or v[_B]<INF/2:out(_G+lims(v,v[_C]+'min',v[_C]+'max',[v[_X]+'-_'+v[_C],v[_X]+'+_'+v[_C]]))
	out('--- Con los datos: ---')
	for v in M.v:
		if v[_a]or v[_P]or v[_m]:out(' F('+v[_C]+') = '+ftxt(dict(v,w=1)))
	for r in M.r:
		if r[_E]=='bal':out(_G+rtxt(M,r[_S])+_J+fm(r[_A]))
		if r[_E]=='fl':f='f'+r[_C][6:];out(_G+f+_J+rtxt(M,r[_S])+(_A9 if r[_A8]<0 else _A1)+fm(abs(r[_A8])));out(_G+lims({_A:r[_A],_B:r[_B],_C:f},fm(r[_A]+r[_A8]),fm(r[_B]+r[_A8]),['','']).split('  :')[0])
	for v in M.v:
		if v[_A]>-INF/2 or v[_B]<INF/2:out(_G+lims(v,fm(v[_A]),fm(v[_B]),['','']).split('  :')[0])
def kkt_terms(M,i,md=_D):
	t=[]
	for r in M.r:
		if i in r[_S]:
			a=r[_S][i]
			if r[_A]==r[_B]:t.append((r['ds']*a,r[_U]))
			else:
				if r[_B]<INF/2:t.append((a,mn(r,_c)))
				if r[_A]>-INF/2:t.append((-a,mn(r,_O)))
	v=M.v[i]
	if v[_B]<INF/2:t.append((_M,v[_X]+'+_'+v[_C]))
	if v[_A]>-INF/2:t.append((-_M,v[_X]+'-_'+v[_C]))
	return t
def dcost(v):
	w=v[_n]
	if v[_a]:return fm(w)+'*('+fm(v[_P])+sg(2*v[_a],v[_C])+_j if w!=1 else'('+fm(v[_P])+sg(2*v[_a],v[_C])+_j
	if v[_P]:return fm(w*v[_P])
	return''
def p_kkt(M,md=_D):
	A=' dL/d'
	if md is _D:out('=== 2) COND. OPTIMALIDAD ===\nL=coste+mult*restr; dL/dx=0:')
	for i in range(len(M.v)):
		v=M.v[i];s=dcost(v)
		for(c,m)in kkt_terms(M,i):
			if md is not _D and abs(md.get(m,0))<1e-12:continue
			s+=sg(c,m)
		s=s.strip()
		if s.startswith('+ '):s=s[2:]
		out(A+v[_C]+_f+(s if s else _k)+_AA)
	if md is _D:
		for r in M.r:
			b=r[_A]
			if b==r[_B]:out(A+r[_U]+_f+rtxt(M,r[_S])+(b and(_A9 if b>0 else _A1)+fm(abs(b))or'')+_AA)
			elif r[_E]==_V:b=b if b>-INF/2 else r[_B];out(A+r[_U]+_f+rtxt(M,r[_S])+(b and(_A9 if b>0 else _A1)+fm(abs(b))or'')+' = 0 si activa ('+r[_U]+'>0); si no, '+r[_U]+'=0\n   (='+r[_C].split(_f,1)[1]+_j)
		out(' + mult*holgura=0, mult>=0')
def tol(v):return 1e-06*(1+abs(v))
def p_hip(M,S,md):
	C=' != 0:\n   ';B='activa -> ';A=' != 0';out('=== 3) HIPOTESIS ===\nActiva: mult!=0; no activa: mult=0');x=S[_V]
	for i in range(len(M.v)):
		v=M.v[i];n=v[_C];a=x[i];L=v[_A]>-INF/2;H=v[_B]<INF/2;u=v[_X]+'+_'+n;d=v[_X]+'-_'+n
		if v[_A]==v[_B]:continue
		if H and abs(a-v[_B])<tol(v[_B]):t=n+_J+fm(v[_B])+' max -> '+u+A+(', '+d+_AA if L else'')
		elif L and abs(a-v[_A])<tol(v[_A]):t=n+_J+fm(v[_A])+' min -> '+d+A+(', '+u+_AA if H else'')
		else:t=(fm(v[_A])+' < 'if L else'')+n+(' < '+fm(v[_B])if H else'')+(' -> '+_J.join([m for(m,c)in zip((d,u),(L,H))if c])+_AA if L or H else' sin limites')+(' marginal'if v['g']in'THBGC'else'')
		out(_G+t)
	for r in M.r:
		if r[_A]==r[_B]:continue
		val=dot(r[_S],x);c=0;e=rtxt(M,r[_S])
		if r[_E]=='fl':c=r[_A8];e='f'+r[_C][6:]
		t=_G+r[_C]+_f
		if r[_B]<INF/2 and abs(val-r[_B])<tol(r[_B]):out(t+B+mn(r,_c)+C+e+_J+fm(r[_B]+c))
		elif r[_A]>-INF/2 and abs(val-r[_A])<tol(r[_A]):out(t+B+mn(r,_O)+C+e+_J+fm(r[_A]+c))
		else:out(t+'no activa -> '+_J.join([m for(m,k)in zip((mn(r,_O),mn(r,_c)),(r[_A]>-INF/2,r[_B]<INF/2))if k])+_AA)
	if not S[_AF]:out(' AVISO: reparto no unico')
def p_sis(M,S,md):
	out('=== 4) SISTEMA ===');p_kkt(M,md);nx=len(M.v);nm=len([1 for(k,v)in md.items()if abs(v)>1e-12]);act=[];x=S[_V]
	for r in M.r:
		if r[_A]==r[_B]:act.append(rtxt(M,r[_S])+_J+fm(r[_A]))
		else:
			val=dot(r[_S],x);e=rtxt(M,r[_S]);c=0
			if r[_E]=='fl':e='f'+r[_C][6:];c=r[_A8]
			if r[_B]<INF/2 and abs(val-r[_B])<tol(r[_B]):act.append(e+_J+fm(r[_B]+c))
			elif r[_A]>-INF/2 and abs(val-r[_A])<tol(r[_A]):act.append(e+_J+fm(r[_A]+c))
	for i in range(nx):
		v=M.v[i]
		if v[_A]!=v[_B]and abs(md.get(v[_X]+'+_'+v[_C],0))>1e-12:act.append(v[_C]+_J+fm(v[_B]))
		elif v[_A]!=v[_B]and abs(md.get(v[_X]+'-_'+v[_C],0))>1e-12:act.append(v[_C]+_J+fm(v[_A]))
	out('y las activas (con =):')
	for a in act:out(_G+a)
LEY=(_A6,'EUR/MW: +1 MW de demanda (/h = CMS EUR/MWh)'),('gam','EUR/hm3: VMA, ahorro por +1 hm3 de agua'),('bet','EUR/MWh: valor de +1 MWh en bateria'),('rho','ahorro si relajas la extra 1 unidad (CO2: EUR/t)'),('sig','EUR/MW: ahorro si sube la capacidad de la linea 1 MW'),('eps+','EUR/hm3: ahorro si sube Vmax 1 hm3'),('eps-','EUR/hm3: ahorro si baja Vmin 1 hm3'),('mu+_PH','EUR/MW: ahorro si sube PHmax 1 MW'),('mu-_PH','EUR/MW: ahorro si baja PHmin 1 MW'),('mu+','EUR/MW: ahorro si sube Pmax 1 MW'),('mu-','EUR/MW: ahorro si baja Pmin 1 MW')
def ley(k):
	for(a,b)in LEY:
		if k.startswith(a):return'\n    -> '+b
	return''
def p_sol(M,S,md):
	A='NO!';out('=== 5) SOLUCION ===')
	for i in range(len(M.v)):out(_G+M.v[i][_C]+_J+fm(S[_V][i]))
	out('Multiplicadores:');ks=sorted(md.keys());bad=0
	for k in ks:
		if abs(md[k])>1e-07*(1+max([abs(w)for w in md.values()]))or k.startswith(_A6)or k.startswith('gam')or k.startswith('bet'):out(_G+k+_J+fm(md[k])+ley(k))
	for k in S.get('ineq',[]):
		if md.get(k,0)<-1e-07:bad=1
	out('Comprobacion:\n mult>=0: '+(A if bad else'OK'));out(' limites no activos: '+('OK'if S[_w]else A))
	if S[_w]and not bad:out('=> hipotesis correcta')
def flows(D,M,S,j):
	if D[_L]<2:return[]
	inj=[-D[_T][nd][j]for nd in range(D[_L])]
	for i in range(len(M.v)):
		if i in M.node and M.per[i]==j:inj[M.node[i][0]-1]+=M.node[i][1]*S[_V][i]
	return[sum([D[_A3][j][k][nd]*inj[nd]for nd in range(D[_L])])for k in range(len(D[_K]))],inj
def cms(D,M,md,j):
	lam=md.get(_A6+pn(D,j),0);h=D[_N][j];res=[]
	for nd in range(D[_L]):
		v=lam;tx=_A6+pn(D,j)
		for k in range(len(D[_K]))if D[_L]>1 else[]:
			if(k,j)not in M.fl:continue
			r=M.r[M.fl[k,j]];sp=md.get(mn(r,_c),0)if r[_B]<INF/2 else 0;sm=md.get(mn(r,_O),0)if r[_A]>-INF/2 else 0;q=D[_A3][j][k][nd]
			if abs(q)>1e-12 and(abs(sp)>1e-12 or abs(sm)>1e-12):v-=q*(sp-sm);tx+=sg(-q,'('+fm(sp)+_O+fm(sm)+_j if sm and sp else fm(sp-sm))
		for r in M.r:
			cD=r.get('dp',{}).get((nd,j),0)
			if cD:
				if r[_A]==r[_B]:y=md.get(r[_U],0);v-=y*cD;tx+=sg(-cD,r[_U])
				else:
					zu=md.get(mn(r,_c),0)if r[_B]<INF/2 else 0;zl=md.get(mn(r,_O),0)if r[_A]>-INF/2 else 0
					if zu or zl:v+=-zu*cD+zl*cD;tx+=sg(-cD,fm(zu))if zu else sg(cD,fm(zl))
		res.append((v/h,tx))
	return res
def p_res(D,M,S,md):
	A=' EUR/MWh';out('=== 6) RESULTADOS ===');x=S[_V];J=D[_W]
	for j in range(J):
		out('');out('------ PERIODO '+(D['pn'][j]if J>1 else'')+' (h='+fm(D[_N][j])+') ------')
		for i in range(len(M.v)):
			if M.per.get(i)==j:out(_G+M.v[i][_C]+_J+fm(x[i]))
		if D[_L]>1:
			f,inj=flows(D,M,S,j)
			for k in range(len(D[_K])):
				ln=D[_K][k];st=''
				if ln[_x]is not _D and abs(f[k]-ln[_x])<tol(ln[_x]):st=' SATURADA +'
				if ln[_y]is not _D and abs(f[k]-ln[_y])<tol(ln[_y]):st=' SATURADA -'
				out(' f'+ln[_z]+_J+fm(f[k])+' MW'+st+(' (+ = de '+ln[_z][0]+' a '+ln[_z][1:]+_j if k==0 else''))
		lam=md.get(_A6+pn(D,j),0);out(' lam'+pn(D,j)+_J+fm(lam)+' EUR/MW (periodo)');cc=cms(D,M,md,j)
		for nd in range(D[_L]):
			v,tx=cc[nd];nn=(str(nd+1)if D[_L]>1 else'')+pn(D,j)
			if not nd:out(' (CMS nudo i = derivada de la Lagrangiana\n  respecto a la demanda del nudo: dL/dDi, /h)')
			out(' CMS'+nn+' = dL/dD'+nn+' /h = ('+tx+')/'+fm(D[_N][j])+'\n    = '+fm(v)+' EUR/MWh = coste de +1 MWh de demanda aqui')
		for r in range(len(D[_p])):
			g=md.get(M.r[M.res[r,j]][_U],0);out(' VMA'+str(r+1)+pn(D,j)+_J+M.r[M.res[r,j]][_U]+_J+fm(g)+' EUR/hm3');out('    = '+fm(g/1e6)+' EUR/m3 (valor de 1 m3 mas)')
			for q in range(len(D[_Z])):
				u=D[_Z][q]
				if u[_AB]==r:out("    gam*q'(PH"+str(q+1)+') = '+fm(g*u[_e]-(md.get(M.r[M.res[u['to'],j]][_U],0)*u[_e]if u['to']>=0 else 0))+A)
		for q in range(len(D[_i])):g=md.get('bet'+str(q+1)+pn(D,j),0);out(' Valor energia bateria'+str(q+1)+_J+fm(g)+A)
		pausa()
	for r in M.r:
		z=(r[_A]>-INF/2 and md.get(mn(r,_O),0))-(r[_B]<INF/2 and md.get(mn(r,_c),0));s=sum([(1 if c>0 else-1)*z*D[_T][n][j]for((n,j),c)in r.get('dp',{}).items()])
		if s:out(_G+r[_C][:7]+' (k*D):\n dCoste/dk = rho*D = '+fm(s)+' EUR\n dCoste/d(kD) = rho = '+fm(abs(z))+' EUR/MW')
	p_eco(D,M,S,md)
def p_eco(D,M,S,md):
	out('\n--- ECONOMIA ---');x=S[_V];tot=_I
	for v in M.v:
		if v[_a]or v[_P]or v[_m]:i=M.ix[v[_C]];tot+=v[_n]*(v[_a]*x[i]**2+v[_P]*x[i]+v[_m])
	out(' Coste total = '+fm(tot)+_A4);cm=[cms(D,M,md,j)for j in range(D[_W])];ing=_I;keys={}
	for i in range(len(M.v)):
		if i in M.node:v=M.v[i];base=v[_C][:-1]if D[_W]>1 else v[_C];j=M.per[i];e=M.node[i][1]*x[i]*D[_N][j]*cm[j][M.node[i][0]-1][0];c=v[_n]*(v[_a]*x[i]**2+v[_P]*x[i]+v[_m]);k=keys.get(base,[_I,_I,_I]);k[0]+=e;k[1]+=c;k[2]+=M.node[i][1]*x[i]*D[_N][j];keys[base]=k;ing+=e
	for k in sorted(keys.keys()):a=keys[k];out(_G+k+': E='+fm(a[2])+' MWh ingreso='+fm(a[0]));out('    coste='+fm(a[1])+' benef='+fm(a[0]-a[1]))
	pago=_I
	for j in range(D[_W]):
		for nd in range(D[_L]):pago+=D[_T][nd][j]*D[_N][j]*cm[j][nd][0]
	out(' Pago demanda = '+fm(pago)+_A4)
	if D[_L]>1:out(' Renta congestion = '+fm(pago-ing))
	pausa();out('--- AHORRO +1 limite ---')
	for k in sorted(md.keys()):
		if(k[-1]in'+-'or'+_'in k or'-_'in k)and md[k]>1e-09:out(_G+k+_J+fm(md[k])+ley(k))
	out(' (por periodo: /h = por hora)')
class Back(Exception):0
class Quit(Exception):0
class Wipe(Exception):0
class Jump(Exception):0
def ev(t):
	t=t.strip()
	if t in(_C,_L):return
	if t in(_U,'M'):return 1e6
	for ch in t:
		if ch not in'0123456789.+-*/()eE ':raise ValueError
	return float(eval(t))
def ask(st,old):
	for l in st.get(_g,[]):out(l)
	p=st[_F]
	if old is not _D:
		if isinstance(old,list):p+=' ['+_G.join([fm(v)if not isinstance(v,str)else v for v in old])+']'
		else:p+=' ['+(old if isinstance(old,str)else fm(old))+']'
	elif _H in st:p+=' (ej '+st[_H]+_j
	while _Y:
		try:a=input(p+_f).strip()
		except EOFError:raise Quit()
		if a in('s',_i):raise Quit()
		if a in(_V,_s):
			if input('Borrar todo? (s/n): ').strip().lower()=='s':raise Wipe()
			continue
		if a in('v',_q):raise Jump()
		if a in(_P,'B'):raise Back()
		if a=='':
			if old is not _D:return old
			out(' Falta dato. Ej: '+st.get(_H,_R));continue
		if st.get(_h)=='txt':return a
		ok=st.get(_w,'')
		if ok and a.lower()in ok.split():return a.lower()
		try:v=[ev(w)for w in a.replace(',',_G).replace(';',_G).split()]
		except Exception:out(' No entiendo. Ej: '+st.get(_H,_R));continue
		n=st.get(_C,1);alt=st.get(_b,[])
		if len(v)!=n and len(v)not in alt:out(' Hacen falta '+str(n)+' numeros. Ej: '+st.get(_H,''));continue
		if not st.get(_A0)and _D in v:out(' Aqui no vale n');continue
		if st.get(_Q):
			if _D in v or[1 for w in v if w!=int(w)or w<st.get(_A,0)or w>st.get(_B,99)]:out(_AK+str(st.get(_A,0))+' y '+str(st.get(_B,99)));continue
			v=[int(w)for w in v]
		return v if n>1 or alt else v[0]
def wizard(title,steps,d):
	out('');out('=== '+title+' ===');out('Enter=deja b=atras v=editar x=borrar\ns=menu n=sin limite');i=0
	while _Y:
		S=steps(d)
		if i>=len(S):return
		st=S[i]
		try:
			d[st[_E]]=ask(st,d.get(st[_E]))
			if'post'in st:d[st[_E]]=st['post'](d[st[_E]],d)
			i+=1
		except Back:
			if i==0:raise
			i-=1;out(' <- atras')
		except Jump:
			for k in range(len(S)):v=d.get(S[k][_E]);out(str(k+1)+_G+S[k][_F].strip()+' ['+(''if v is _D else _G.join([fm(w)if not isinstance(w,str)else w for w in v])if isinstance(v,list)else v if isinstance(v,str)else fm(v))+']')
			try:
				j=input(_AL).strip()
				if j:i=max(0,min(len(S)-1,int(j)-1))
			except Exception:0
def per(d):return['A','B','C',_T,_r,'F','G',_Z][:d.get(_W,1)]
def dem(x,d):
	try:D=mkD(d,_Y)
	except Exception:return x
	c={}
	for j in range(D[_W]):
		c[sum([D[_T][n][j]for n in range(D[_L])])]='DT'+pn(D,j)
		for n in range(D[_L]if D[_L]>1 else 0):c.setdefault(D[_T][n][j],_T+str(n+1)+pn(D,j))
	t='';w=0;b=''
	for ch in x+_G:
		if ch.isdigit()or ch=='.'and b:
			if w:t+=ch
			else:b+=ch
			continue
		if b:
			v=float(b);k=c.get(v)
			if k and v and input('Es '+b+' la demanda '+k+'? 1=si: ').strip()==_R:b=k
			t+=b;b=''
		w=ch.isalpha()or w and ch=='_';t+=ch
	return t.strip()
def steps(d):
	F='embalse origen y destino (0=rio)';E='Grupo ';D=' 0 = en ';C='(fuera de servicio en un periodo:';B='Linea ';A='nudo';S=[{_E:_W,_F:_AM,_Q:1,_A:1,_B:8,_H:'2'}]
	if _W not in d:return S
	J=d[_W];S.append({_E:_N,_F:'Horas de cada periodo ('+_G.join(per(d))+_j,_C:J,_H:_G.join(['8']*J)});S.append({_E:_L,_F:'N. nudos (1=sin red)',_Q:1,_A:1,_B:8,_H:'3'})
	if _L not in d:return S
	N=d[_L]
	if N>1:
		S.append({_E:'sl',_F:'Nudo slack (referencia)',_Q:1,_A:1,_B:N,_H:_R});S.append({_E:'qm',_F:'Red: 1=lineas y  2=dan Q~',_Q:1,_A:1,_B:2,_H:_R,_g:['(x: y=1/x)']});S.append({_E:'nl',_F:'N. lineas',_Q:1,_A:1,_B:12,_H:'3'})
		for k in range(d.get('nl',0)):
			if d.get('qm')==1:S.append({_E:_K+str(k),_F:B+str(k+1)+': desde hasta y',_C:3,_b:[3+J],_H:'1 2 4',_g:[C,' 1 2 4 '+_G.join([_R]*(J-1))+D+per(d)[-1]+' no esta)']if k==0 and J>1 else[]})
			else:S.append({_E:_K+str(k),_F:B+str(k+1)+': desde hasta',_C:2,_b:[2+J],_H:'1 2',_g:[C,' 1 2 '+_G.join([_R]*(J-1))+D+per(d)[-1]+' no esta;',' Q~ siempre la de la red completa)']if k==0 and J>1 else[]});S.append({_E:'Q'+str(k),_F:' Fila de Q~ ('+str(N)+' valores, 0 en slack)',_C:N,_H:_G.join(['1/3']*N)})
			S.append({_E:'F'+str(k),_F:' Fmax Fmin MW (n=sin limite)',_C:2,_b:[1],_A0:1,_H:'400 -400'})
	for j in range(J):S.append({_E:_T+str(j),_F:'Demanda periodo '+per(d)[j]+' en cada nudo'if J>1 else'Demanda en cada nudo',_C:N,_H:_G.join(['100']*N),_g:['(renovable fija: restala)']if j==0 else[]})
	S.append({_E:'ng',_F:'N. grupos termicos/renov.',_Q:1,_A:0,_B:8,_H:'2'})
	for g in range(d.get('ng',0)):
		if N>1:S.append({_E:'Tn'+str(g),_F:E+str(g+1)+': nudo',_Q:1,_A:1,_B:N,_H:_R})
		S.append({_E:'Tc'+str(g),_F:E+str(g+1)+': a b c de F=c+bP+aP^2',_C:3,_b:[4],_H:'0.02 20 1500',_g:['(si C(P)=b+mP -> a=m/2; eolica: 0 0 0;',' perdidas k*P: a b c k)']if g==0 else[]});S.append({_E:'Tl'+str(g),_F:' Pmin Pmax (o 2 por periodo)',_C:2,_b:[2*J],_A0:1,_H:'100 1000'})
	S.append({_E:'nr',_F:'N. embalses (0=sin hidro)',_Q:1,_A:0,_B:4,_H:_R});nr=d.get('nr',0)
	for r in range(nr):
		e=_AG+str(r+1)+_f;S.append({_E:'Rv'+str(r),_F:e+'V0 Vmin Vmax hm3',_C:3,_A0:1,_H:'5 1 8',_g:["(solo total: V0=total,n n,Vf 0;\n si MWh: q'=m)"]if r==0 else[]});S.append({_E:'Rf'+str(r),_F:' Vf hm3 (i=V0, n=libre)',_w:'i',_A0:1,_b:[2],_H:'i',_g:['(n w = libre con valor final',' w EUR/hm3)']if r==0 else[]});S.append({_E:'Ra'+str(r),_F:' Aportacion hm3/h (1 o '+str(J)+' valores)',_C:J,_b:[1],_H:'0.4',_g:['(m3/h -> *1e-6; m3/s -> *0.0036)']if r==0 else[]});S.append({_E:'Rs'+str(r),_F:' Puede verter? 1=si 0=no',_Q:1,_A:0,_B:1,_H:_R})
		if nr>1:S.append({_E:'Rd'+str(r),_F:' Vierte al embalse (0=rio)',_Q:1,_A:0,_B:nr,_H:_k})
	if nr:
		S.append({_E:'nh',_F:'N. turbinas hidro',_Q:1,_A:0,_B:4,_H:_R})
		for t in range(d.get('nh',0)):
			e='Turbina '+str(t+1)+_f
			if N>1:S.append({_E:'Hn'+str(t),_F:e+A,_Q:1,_A:1,_B:N,_H:'2'})
			if nr>1:S.append({_E:'Hr'+str(t),_F:e+F,_C:2,_H:'1 0'})
			S.append({_E:'Hq'+str(t),_F:e+"q'=e m3/MWh [k m3/h] [c]",_C:1,_b:[2,3],_H:'2000',_g:['(q hm3/MWh -> *1e6;',' q=e*PH+k-c*Vmedio: e k c)']if t==0 else[]});S.append({_E:'Hl'+str(t),_F:' PHmin PHmax MW',_C:2,_A0:1,_H:'0 800'})
		S.append({_E:'np',_F:'N. bombeos',_Q:1,_A:0,_B:3,_H:_k})
		for t in range(d.get('np',0)):
			e='Bombeo '+str(t+1)+_f
			if N>1:S.append({_E:'Bn'+str(t),_F:e+A,_Q:1,_A:1,_B:N,_H:'2'})
			S.append({_E:'Br'+str(t),_F:e+F,_C:2,_H:'2 1'});S.append({_E:'Bq'+str(t),_F:' qb m3 por MWh bombeado',_H:'210'});S.append({_E:'Bl'+str(t),_F:' DHmin DHmax MW',_C:2,_A0:1,_H:'0 350'})
	S.append({_E:'ns',_F:'N. baterias',_Q:1,_A:0,_B:3,_H:_k})
	for t in range(d.get('ns',0)):
		e='Bateria '+str(t+1)+_f
		if N>1:S.append({_E:'Sn'+str(t),_F:e+A,_Q:1,_A:1,_B:N,_H:'3'})
		S.append({_E:'Se'+str(t),_F:e+'E0 Emin Emax MWh',_C:3,_A0:1,_H:'50 n n'});S.append({_E:'Sf'+str(t),_F:' Ef (i=E0, n=libre)',_w:'i',_A0:1,_H:'i'});S.append({_E:'Sp'+str(t),_F:' GENmax CONmax MW',_C:2,_H:'25 25'});S.append({_E:'Sr'+str(t),_F:' Rend. carga y descarga',_C:2,_H:'0.9 1',_g:['(E=E-GEN/rd+rc*CON)']})
	S.append({_E:'nx',_F:'Restricciones extra',_Q:1,_A:0,_B:9,_H:_k})
	if d.get('nx',0):
		try:nm=_G.join([v[_C]for v in model(mkD(d,_Y)).v])
		except Exception:nm='?'
	a='A'if J>1 else''
	for k in range(d.get('nx',0)):S.append({_E:_s+str(k),_h:'txt',_F:'Extra '+str(k+1),_H:'P2'+a+'+P3'+a+'>=220','post':dem,_g:['Variables: '+nm,'tipo+n.+periodo:']+[t for(c,t)in(('P','P termico MW'),('PH','PH turbina MW'),('SP','SP vertido hm3/h'),(_q,'V volumen hm3'),('DH','DH bombeo MW'),(_r,'E bateria MWh'))if _G+c in _G+nm]+['D2'+a+': demanda nudo 2; DT'+a+': total','Pmin/Pmax: no aqui','Usa * y <= >= =','ej: 0.1*DT'+a+'<=200-P1'+a]if k==0 else[]})
	return S
def lim(v):return-INF if v[0]is _D else v[0],INF if v[1]is _D else v[1]
def mkD(d,nox=_d):
	J=d[_W];N=d[_L];D={_W:J,_N:d[_N]if J>1 else[d[_N]],'pn':per(d),_L:N,'Qt':[],_A3:[0]*J,_A7:[],_K:[],_o:[],_p:[],_Z:[],'P':[],_i:[],_s:[]}
	if not isinstance(D[_N],list):D[_N]=[D[_N]]
	D[_T]=[[_I]*J for i in range(N)]
	for j in range(J):
		v=d[_T+str(j)];v=v if isinstance(v,list)else[v]
		for i in range(N):D[_T][i][j]=v[i]
	if N>1:
		nl=d['nl']
		if d['qm']==1:
			ls=[(int(d[_K+str(k)][0]),int(d[_K+str(k)][1]),d[_K+str(k)][2])for k in range(nl)];D['Qt']=netmats(N,d['sl'],ls)[4]
			for j in range(J):
				on=[k for k in range(nl)if(d[_K+str(k)][3:]or[1]*J)[j]]
				if len(on)<nl:Q=netmats(N,d['sl'],[ls[k]for k in on])[4];D[_A3][j]=[Q[on.index(k)]if k in on else[_I]*N for k in range(nl)];D[_A7]+=[(k,j)for k in range(nl)if k not in on]
		else:
			D['Qt']=[d['Q'+str(k)]if isinstance(d['Q'+str(k)],list)else[d['Q'+str(k)]]for k in range(nl)]
			for j in range(J):
				Q=[r[:]for r in D['Qt']]
				for m in range(nl):
					if not(d[_K+str(m)][2:]or[1]*J)[j]:
						a,b=int(d[_K+str(m)][0])-1,int(d[_K+str(m)][1])-1;t=1-Q[m][a]+Q[m][b]
						if abs(t)<1e-09:out('!! Linea '+str(m+1)+' radial: no se puede quitar');continue
						Q=[[Q[k][i]+(Q[k][a]-Q[k][b])/t*Q[m][i]for i in range(N)]if k!=m else[_I]*N for k in range(nl)];D[_A7]+=[(m,j)]
				D[_A3][j]=Q
		D[_A3]=[D[_A3][j]or D['Qt']for j in range(J)]
		for k in range(nl):
			f=d['F'+str(k)]
			if not isinstance(f,list):f=[f]
			if len(f)==1:f=[f[0],_D if f[0]is _D else-f[0]]
			L=d[_K+str(k)];D[_K].append({_z:str(int(L[0]))+str(int(L[1])),_x:f[0],_y:f[1]})
	for g in range(d.get('ng',0)):
		c=d['Tc'+str(g)];l=d['Tl'+str(g)]
		if len(l)==2:l=l*J
		lo=[-INF if l[2*j]is _D else l[2*j]for j in range(J)];hi=[INF if l[2*j+1]is _D else l[2*j+1]for j in range(J)];D[_o].append({_A2:d.get('Tn'+str(g),1),_a:c[0],_P:c[1],_m:c[2],_E:(c+[0])[3],_A:lo,_B:hi})
	nr=d.get('nr',0)
	for r in range(nr):
		v=d['Rv'+str(r)];f=d['Rf'+str(r)];a=d['Ra'+str(r)];a=a if isinstance(a,list)else[a]
		if len(a)==1:a=a*J
		w=0
		if isinstance(f,list):w=(f+[0])[1];f=f[0]
		D[_p].append({'v0':v[0],'vmin':-INF if v[1]is _D else v[1],'vmax':INF if v[2]is _D else v[2],_n:w,'vf':v[0]if f=='i'else f,'r':a,'sp':d['Rs'+str(r)],'dn':d.get('Rd'+str(r),0)-1})
	for t in range(d.get('nh',0)if nr else 0):
		q=d['Hq'+str(t)];q=q if isinstance(q,list)else[q];q=q+[_I]*(3-len(q))
		if q[0]<.1:q=[q[0]*1e6,q[1]]
		rr=d.get('Hr'+str(t),[1,0]);lo,hi=lim(d['Hl'+str(t)]);D[_Z].append({_A2:d.get('Hn'+str(t),1),_AB:int(rr[0])-1,'to':int(rr[1])-1,_e:q[0]*1e-06,'k0':q[1]*1e-06,_m:q[2],_A:lo,_B:hi})
		if q[2]:D[_p][int(rr[0])-1]['hc']=1
	for t in range(d.get('np',0)if nr else 0):rr=d['Br'+str(t)];lo,hi=lim(d['Bl'+str(t)]);D['P'].append({_A2:d.get('Bn'+str(t),1),'fr':int(rr[0])-1,'to':int(rr[1])-1,_e:d['Bq'+str(t)]*1e-06,_A:lo,_B:hi})
	for t in range(d.get('ns',0)):e=d['Se'+str(t)];f=d['Sf'+str(t)];p=d['Sp'+str(t)];rd=d['Sr'+str(t)];D[_i].append({_A2:d.get('Sn'+str(t),1),'e0':e[0],'emin':-INF if e[1]is _D else e[1],'emax':INF if e[2]is _D else e[2],'ef':e[0]if f=='i'else f,'gm':p[0],'cm':p[1],'ec':rd[0],'ed':rd[1]})
	if not nox:D[_s]=[d[_s+str(k)]for k in range(d.get('nx',0))]
	return D
def chk(d):
	N=d.get(_L,1);m=0
	for(i,s)in enumerate(steps(d)):
		k=s[_E];v=d.get(k);t=''
		if k not in d:
			if k[0]!=_C and k[1]!=_C and k[:2]not in'HrRd':t='falta'
		elif not isinstance(v,list):0
		elif k[:2]in('Tl','Hl','Bl')or k[0]=='F':
			for j in range(0,len(v)-1,2):
				a,b=v[j],v[j+1]
				if a is not _D and b is not _D and(a<b if k[0]=='F'else a>b):t='minimo > maximo'
		elif k[0]==_K:
			a,b=int(v[0]),int(v[1])
			if a==b or min(a,b)<1 or max(a,b)>N:t='nudo no valido'
		elif k[:2]in('Rv','Se'):
			a,b,c=v
			if b is not _D and a<b or c is not _D and a>c:t='V0 fuera de limites'
		if t:out('!! Dato '+str(i+1)+' ('+s[_F].strip()+'): '+t);m=1
	if m:out('Corrige: 1, v, n. dato')
	return m
def p_red(d):
	N=d[_L]
	if N<2:out('No hay red (1 nudo)');return
	out('=== RED (slack = nudo '+str(d['sl'])+') ===')
	if d['qm']!=1:Qt=mkD(d)['Qt'];pmat('Q~',Qt)
	else:p_net(d,N);Qt=mkD(d)['Qt']
	a=input('dF=Q~*dP? dP nudos o Enter: ')
	if a.strip():
		v=[ev(x)for x in a.split()]+[0]*N;out('dF = Q~*['+_G.join([fm(x)for x in v[:N]])+']')
		for k in range(len(Qt)):L=d[_K+str(k)];out(' dF'+str(int(L[0]))+str(int(L[1]))+_J+fm(sum([Qt[k][i]*v[i]for i in range(N)])))
def p_net(d,N):ls=[(int(d[_K+str(k)][0]),int(d[_K+str(k)][1]),d[_K+str(k)][2])for k in range(d['nl'])];T,B,Br,Bi,Qt=netmats(N,d['sl'],ls);out('Filas = lineas '+_G.join([str(a)+_O+str(b)for(a,b,y)in ls]));out('T: +y desde, -y hasta');pmat(_o,T);out('B: Bii = suma y; Bij = -yij');pmat('B',B);out('B~ = B sin fila/col slack');pmat('B~',Br);pmat('B~^-1',Bi);out('Q~ = T~*B~^-1');pmat('Q~',Qt);out('f=Q~(P-D)')
def itera(D):
	C='lo0';B='hi0';A=' NO cumple';J=D[_W];L=D[_K];on=[];o0=D[_A7]
	for it in range(1,9):
		D[_A7]=o0+[(k,j)for k in range(len(L))for j in range(J)if(k,j)not in on];M=model(D);G=[i for i in M.node if M.v[i][_a]>0 or M.v[i][_C][:2]=='PH']
		for i in G:
			for e in(_A,_B):
				M.v[i][e+_k]=M.v[i][e]
				if(i,e)not in on:M.v[i][e]=(1-2*(e==_A))*INF
		S=optimize(M);out('=== HIPOTESIS '+str(it)+' ===');out(' con limite: '+(_G.join([M.v[a][_C]+('<=max'if b==_B else'>=min')if isinstance(b,str)else'f'+L[a][_z]+pn(D,b)for(a,b)in on])or'nada'))
		if not S[_w]:out(' no factible');break
		x=S[_V];mal=[];out(_G+'  '.join([M.v[i][_C]+'='+fm(x[i])for i in M.node]))
		for i in G:
			v=M.v[i]
			if(i,_B)not in on and x[i]>v[B]+1e-06:out(_G+v[_C]+_J+fm(x[i])+' > max '+fm(v[B])+A);mal.append((i,_B))
			if(i,_A)not in on and x[i]<v[C]-1e-06:out(_G+v[_C]+_J+fm(x[i])+' < min '+fm(v[C])+A);mal.append((i,_A))
		for j in range(J):
			f=flows(D,M,S,j)[0]if L else[]
			for k in range(len(L)):
				a,b=L[k][_x],L[k][_y]
				if(k,j)in o0 or(k,j)in on:continue
				t=' f'+L[k][_z]+pn(D,j)+_J+fm(f[k])
				if a is not _D and f[k]>a+1e-06:out(t+' > '+fm(a)+A);mal.append((k,j))
				elif b is not _D and f[k]<b-1e-06:out(t+' < '+fm(b)+A);mal.append((k,j))
				elif a is not _D or b is not _D:out(t+' cumple')
		pausa()
		if not mal:out(' => todo cumple: hipotesis buena');break
		out(' => pongo el limite a lo que no cumple');on+=mal
	D[_A7]=o0
def solve_show(d,full,nolin=_d):
	D=mkD(d)
	if nolin:
		for L in D[_K]:L[_x]=_D;L[_y]=_D
	M=model(D);out('Resolviendo...');S=optimize(M);md=mults(M,S)
	if not S[_w]:
		out('!! NO FACTIBLE: no hay solucion con estos datos.\nRevisa demanda, Pmin/Pmax y extras (1 -> v):')
		for x in D[_s]:out(_G+x)
		return
	if full:
		p_form(M);pausa();p_kkt(M);pausa();itera(D)
		if D[_K]and not[1 for L in D[_K]if L[_x]is not _D or L[_y]is not _D]:out('!! Lineas con Fmax Fmin = n: sin sigmas.\nSi dan capacidad (ej 400): 1 -> v ->\n Fmax Fmin = 400')
	p_hip(M,S,md);pausa()
	if full:p_sis(M,S,md);pausa()
	p_sol(M,S,md);pausa();p_res(D,M,S,md)
	if S.get(_b):
		out('AVISO: degenerado:');x2,y2,z2=S[_b][0];S2=dict(S);S2[_V]=x2;S2['y']=y2;S2['z']=z2;md2=mults(M,S2)
		for k in sorted(md2.keys()):
			if abs(md2[k]-md.get(k,0))>1e-06:out('  '+k+_J+fm(md2[k]))
	return D,M,S,md
def pstep(d):
	S=[{_E:'pt',_F:_AN,_Q:1,_A:1,_B:9,_H:_R,_g:['1 Demanda de un nudo y periodo','2 Demanda total periodo','3 Pmax grupo','4 Limite linea (+ y -)','5 RHS restriccion extra','6 Aportacion embalse','7 Admitancia y (no lineal)','8 Coste b de grupos (+coef*p)','9 Valor agua final w']}];t=d.get('pt')
	if t in(1,2):
		if t==1:S.append({_E:_A5,_F:'Nudo',_Q:1,_A:1,_B:8,_H:_R})
		S.append({_E:'pj',_F:'Periodo (1=A,2=B..)',_Q:1,_A:1,_B:8,_H:_R})
	elif t==8:S.append({_E:'pc',_F:'Grupo coef (b=b+coef*p)',_C:2,_b:[4,6],_H:'2 1 3 0.5'})
	elif t:S.append({_E:_A5,_F:'N. grupo/linea/restr./embalse',_Q:1,_A:1,_B:12,_H:_R})
	S.append({_E:'pr',_F:_AO,_C:2,_H:'350 1000'});return S
def setpar(d,pd,p):
	e=dict(d);t=pd['pt']
	if t in(1,2):
		j=pd['pj']-1;k=_T+str(j);v=e[k];v=list(v)if isinstance(v,list)else[v]
		if t==1:v[pd[_A5]-1]=p
		else:s=sum(v);v=[w*p/s for w in v]if s else[p/len(v)]*len(v)
		e[k]=v
	elif t==3:
		k='Tl'+str(pd[_A5]-1);l=list(e[k])
		for i in range(1,len(l),2):l[i]=p
		e[k]=l
	elif t==4:e['F'+str(pd[_A5]-1)]=[p,-p]
	elif t==5:
		k=_s+str(pd[_A5]-1);tx=e[k]
		for op in('<=','>=','='):
			if op in tx:e[k]=tx.split(op)[0]+op+repr(p);break
	elif t==6:e['Ra'+str(pd[_A5]-1)]=p
	elif t==9:e['Rf'+str(pd[_A5]-1)]=[_D,p]
	elif t==7:k=_K+str(pd[_A5]-1);l=list(e[k]);l[2]=p;e[k]=l
	else:
		c=pd['pc']
		for i in range(0,len(c),2):k='Tc'+str(int(c[i])-1);l=list(e[k]);l[1]+=c[i+1]*p;e[k]=l
	return e
def snap(d):
	D=mkD(d);M=model(D);S=optimize(M);md=mults(M,S);v={}
	for i in range(len(M.v)):v[M.v[i][_C]]=S[_V][i]
	for k in md:v[k]=md[k]
	for j in range(D[_W]):
		cc=cms(D,M,md,j)
		for nd in range(D[_L]):v['CMS'+(str(nd+1)if D[_L]>1 else'')+pn(D,j)]=cc[nd][0]
		if D[_L]>1:
			f,inj=flows(D,M,S,j)
			for k in range(len(D[_K])):v['f'+D[_K][k][_z]+pn(D,j)]=f[k]
	sig=[]
	for k in sorted(md.keys()):
		if k in S['ineq']and md[k]>1e-07*(1+abs(md[k])):sig.append(k)
	x=S[_V]
	for i in range(len(M.v)):
		w=M.v[i]
		if w[_B]<INF/2 and abs(x[i]-w[_B])<tol(w[_B])or w[_A]>-INF/2 and abs(x[i]-w[_A])<tol(w[_A]):
			if w[_X]+'+_'+w[_C]not in sig and w[_X]+'-_'+w[_C]not in sig:sig.append(w[_C]+'@lim')
	return v,_G.join(sig),S[_w]
def param(d):
	B='INFACTIBLE';A='ERROR';pd={};wizard('ANALISIS PARAMETRICO',pstep,pd);a,b=sorted(pd['pr']);n=24;pts=[a+(b-a)*i/n for i in range(n+1)];res=[]
	for p in pts:
		out(' p='+fm(p))
		try:v,sg_,ok=snap(setpar(d,pd,p))
		except Exception:v,sg_,ok={},A,_d
		res.append((p,v,sg_ if ok else B))
	segs=[];i=0
	while i<=n:
		j=i
		while j+1<=n and res[j+1][2]==res[i][2]:j+=1
		segs.append([res[i],res[j]]);i=j+1
	bk=[]
	for q in range(len(segs)-1):
		lo=segs[q][1];hi=segs[q+1][0]
		for it in range(25):
			m=(lo[0]+hi[0])/2
			try:v,sg_,ok=snap(setpar(d,pd,m))
			except Exception:v,sg_,ok={},A,_d
			r=m,v,sg_ if ok else B
			if r[2]==lo[2]:lo=r
			else:hi=r
		segs[q][1]=lo;segs[q+1][0]=hi;bk.append((lo[0]+hi[0])/2)
	E=[a]+bk+[b];G=[];F=[a]
	for q in range(len(segs)):
		if E[q+1]-E[q]>(b-a)/999 or q==len(segs)-1 and not G:G.append(segs[q]);F.append(E[q+1])
		elif G:F[-1]=E[q+1]
	segs=G
	def sn(p):
		try:v,sg_,ok=snap(setpar(d,pd,p));return p,v,sg_ if ok else B
		except Exception:return p,{},A
	fits=[]
	for q in range(len(segs)):
		a0,a1=F[q],F[q+1];s0=sn(a0+(a1-a0)/3);s1=sn(a0+2*(a1-a0)/3);f={};dp=s1[0]-s0[0]
		for k in s0[1]:
			v0=s0[1][k];al=(s1[1].get(k,v0)-v0)/dp if dp else 0
			if abs(al)<1e-07*(1+abs(v0)):al=0
			f[k]=al,v0-al*s0[0]
		fits.append((s0[2],f))
	for q in range(1,len(segs)):
		f=fits[q-1][1];g=fits[q][1];m=0
		for k in f:
			if k in g and k[0]in'PVfSDE'and pd['pt']-7:
				da=f[k][0]-g[k][0];x=(g[k][1]-f[k][1])/da if da else 0
				if abs(da)>m and abs(x-F[q])<(b-a)/50:m=abs(da);F[q]=x
	out('\n=== RESULTADO ===');out(_AP+', '.join([fm(x,6)for x in F[1:-1]])if F[2:]else'Sin cambios')
	for q in range(len(segs)):
		out('');out('--- Tramo '+str(q+1)+_f+fm(F[q])+_AQ+fm(F[q+1])+' ---');sg_,f=fits[q];out(' activas: '+(sg_ or'(ninguna)'))
		if sg_ in(B,A):continue
		for k in sorted(f):
			al,be=f[k]
			if abs(al)+abs(be)>1e-09:out(_G+k+_J+(fm(be)+sg(al,_F)if al else fm(be))+ley(k))
		pausa()
DAT={}
def main():
	out('\nESE - Final ESEE')
	while _Y:
		try:
			out('\n===== ESE final =====\n1 Datos\n2 Resolver paso a paso\n3 Resolver (resumen)\n4 Matrices red\n5 Sin limites lineas\n6 Parametrico\n7 EXPANSION\n0 Salir')
			try:a=input('Opcion: ').strip()
			except EOFError:return
			if a in(_k,'s',_i):return
			if a==_R:wizard('DATOS',steps,DAT);out('Guardado. Opcion 2 o 3.')
			elif a=='7':umain();continue
			elif a in('2','3','4','5','6'):
				if _L not in DAT:out('Mete datos (1)');continue
				if chk(DAT):continue
				if a=='2':solve_show(DAT,_Y)
				elif a=='3':solve_show(DAT,_d)
				elif a=='4':p_red(DAT)
				elif a=='5':solve_show(DAT,_d,_Y)
				elif a=='6':param(DAT)
				pausa()
		except Quit:out('(datos guardados)')
		except Wipe:DAT.clear();out('** BORRADO **')
		except(Back,Jump):0
		except KeyboardInterrupt:out(_AR)
		except Exception as e:
			out('Error: '+str(e))
			if not chk(DAT):out('Revisa datos (1 -> v)')
def uask(p,n=1,ej=_R,nn=0,old=_D,alt=_D):return ask({_F:p,_C:n,_H:ej,_A0:nn,_b:alt or[]},old)
def aski(p,lo,hi,ej,old=_D):
	while _Y:
		v=uask(p,1,ej,0,old)
		if v==int(v)and lo<=v<=hi:return int(v)
		out(_AK+str(lo)+' y '+str(hi))
EX={}
EL={}
def wiz(sf,d):
	A='Precio CO2';out('Enter=deja b=atras v=ir a dato s=menu');LB={'dy':'Dias/ano','nb':_AM,_t:_AH,_AC:'Coste ENS',_AD:A,_S:A,'hy':'Hidro',_C:_AS,_P:'Periodo ',_h:_AI,_F:'Punto '};i=0
	while _Y:
		S=sf(d)
		if i>=len(S):return
		k=S[i][0]
		try:d[k]=S[i][1](d.get(k));i+=1
		except Back:
			if i:i-=1
			else:raise
		except Jump:
			for q in range(len(S)):kk=S[q][0];v=d.get(kk);out(str(q+1)+_G+(LB[kk]if kk in LB else LB[kk[0]]+str(int(kk[1:])+1))+' ['+(_G.join([fm(w)if w is not _D else _C for w in v])if isinstance(v,list)else _C if v is _D else fm(v))+']')
			try:
				j=input(_AL).strip()
				if j:i=max(0,min(len(S)-1,int(j)-1))
			except Exception:0
def ex_datos():
	out('\n=== EXPANSION: DATOS ===')
	def sf(d):
		B='ano';A='dia';S=[('dy',lambda o:uask('Dias/ano (365; 1 si dan h/ano)',1,'365',0,o)),('nb',lambda o:aski('N. periodos de demanda',1,10,'6',o))]
		for b in range(d.get('nb')or 0):S.append((_P+str(b),lambda o,b=b:uask('Periodo '+str(b+1)+': MW y h/'+(A if d['dy']!=1 else B),2,'3400 4',0,o)))
		S.append((_t,lambda o:aski(_AH,1,6,'3',o)))
		for t in range(d.get(_t)or 0):S.append((_h+str(t),lambda o,t=t:(lambda T:T+[0,_D][len(T)-2:]if len(T)<4 else T)(uask(_AI+str(t+1)+': CF CV [emis Pmax]'+('\n(CF EUR/MW-ano, CV EUR/MWh, emis t/MWh,\n Pmax MW o n; 2 o 4 numeros)'if not t else''),4,'0 20 1.2 250',1,o,[2]))))
		S+=[(_AC,lambda o:uask(_AT,1,'105',1,o,[1])),(_AD,lambda o:uask(_AU,1,_k,0,o)),('hy',lambda o:uask('Hidro: Pmax MW, MWh/'+(A if d['dy']!=1 else B)+' [coste fijo EUR] (0 0=no)',2,'275 4300',0,o,[3]))];return S
	wiz(sf,EX);EX[_u]=EX[_AC][0]
def ex_blocks(d):
	w=d['dy'];B={}
	for b in range(d['nb']):mw,h=d[_P+str(b)];B[mw]=B.get(mw,0)+h*w
	return[(m,B[m])for m in sorted(B,reverse=_Y)]
def ex_cv(d,t):T=d[_h+str(t)];return T[1]+(T[2]or 0)*d[_AD]
def ex_resolver(d=_D):
	A='gamH';d=d or EX;R=[];B=ex_blocks(d);out('Monotona: MW, h/ano, h acum.');ac=0
	for(m,h)in B:ac+=h;out(_G+fm(m)+'  '+fm(h)+'  '+fm(ac))
	nt=d[_t];out('\n=== 1) CV ===');cvs=[]
	for t in range(nt):T=d[_h+str(t)];cv=ex_cv(d,t);cvs.append(cv);out(' T'+str(t+1)+': CV = '+fm(T[1])+_A1+fm(T[2]or 0)+_l+fm(d[_AD])+_J+fm(cv)+' EUR/MWh;  CF = '+fm(T[0]))
	out('=== 2) CORTES CF + CV*H ===\nH = horas/ano a partir de las que compensa la de CV bajo');names=[_o+str(t+1)for t in range(nt)];cf=[d[_h+str(t)][0]for t in range(nt)]
	if d[_u]is not _D:names.append('ENS');cf.append(_I);cvs.append(d[_u])
	for i in range(len(names)):
		for j in range(i+1,len(names)):
			if abs(cvs[i]-cvs[j])>1e-12:H=(cf[i]-cf[j])/(cvs[j]-cvs[i]);out(_G+names[i]+_O+names[j]+': H = ('+fm(cf[i])+_O+fm(cf[j])+')/('+fm(cvs[j])+_O+fm(cvs[i])+') = '+fm(H)+' h')
	pausa();M=Mod();nb=len(B);hy=[d['hy'][0],d['hy'][1]*d['dy']]+d['hy'][2:];xs=[]
	for t in range(nt):T=d[_h+str(t)];xs.append(M.var(_s+str(t+1),0,INF if T[3]is _D else T[3],0,T[0],0,1,_v))
	gs={}
	for b in range(nb):
		mw,h=B[b];co={};ac=sum([B[q][1]for q in range(b+1)])
		for t in range(nt):T=d[_h+str(t)];Hc=min([(cf[j]-cf[t])/(cvs[t]-cvs[j])for j in range(nt)if cvs[j]<cvs[t]]or[0]);i=M.var('G'+str(t+1)+'_'+str(b+1),T[3]if T[3]is not _D and ac<=Hc+1e-09 else 0,INF,0,cvs[t],0,h,_v);gs[t,b]=i;co[i]=_M
		if hy[0]>0:i=M.var('H_'+str(b+1),0,hy[0],0,0,0,h,_v);gs[_N,b]=i;co[i]=_M
		if d[_u]is not _D:i=M.var('ENS_'+str(b+1),0,INF,0,d[_u],0,h,_v);gs[_e,b]=i;co[i]=_M
		M.con('Demanda tramo '+str(b+1),co,mw,mw,_A6+str(b+1),-1)
		for t in range(nt):M.con('G'+str(t+1)+'_'+str(b+1)+'<=X'+str(t+1),{gs[t,b]:_M,xs[t]:-_M},-INF,_I,'cap'+str(t+1)+'_'+str(b+1))
	if hy[0]>0:
		co={}
		for b in range(nb):co[gs[_N,b]]=B[b][1]
		M.con('Energia hidraulica',co,-INF,hy[1],A)
	S=optimize(M);md=mults(M,S);x=S[_V]
	if not S[_w]:out('!! falta capacidad')
	out('=== 3) MIX OPTIMO (MW) ===\nE = energia MWh/ano; fijo = CF*MW; var = CV*E');tot_f=_I;tot_v=_I
	for t in range(nt):
		X=x[xs[t]];e=sum([x[gs[t,b]]*B[b][1]for b in range(nb)])
		if e<.001:X=e=0
		cfx=cf[t]*X;cvx=cvs[t]*e;tot_f+=cfx;tot_v+=cvx;R.append((X,e));out(' T'+str(t+1)+_J+fm(X)+_AE+fm(e)+' MWh');out('   fijo = '+fm(cfx)+'  var = '+fm(cvx)+_A4)
		if X>0:out('   horas uso = '+fm(e/X))
	if hy[0]>0:eh=sum([x[gs[_N,b]]*B[b][1]for b in range(nb)]);out(' Hidraulica: E = '+fm(eh)+' MWh; por tramo (MW):');out('   '+_G.join([fm(x[gs[_N,b]])for b in range(nb)]));out('   VMA hidro = '+fm(md.get(A,0))+' EUR/MWh (+1 MWh de agua)')
	if d[_u]is not _D:en=[x[gs[_e,b]]for b in range(nb)];ee=sum([en[b]*B[b][1]for b in range(nb)]);R.append((max(en),ee));out(' ENS: Pmax = '+fm(max(en))+' MW; E = '+fm(ee)+' MWh');tot_v+=ee*d[_u];out('   coste ENS = '+fm(ee*d[_u]))
	if hy[2:]:tot_f+=hy[2];out(' + coste fijo hidro = '+fm(hy[2]))
	out(_AV+fm(tot_f)+_A4);out(_AW+fm(tot_v)+_A4);out(_AJ+fm(tot_f+tot_v)+_A4)
	if SIL[0]:return R,tot_f+tot_v
	pausa();out('=== 4) POR TRAMO ===')
	for b in range(nb):
		mw,h=B[b];s=' Tramo '+str(b+1)+' ('+fm(mw)+' MW, '+fm(h)+' h): ';parts=[]
		for t in range(nt):
			if x[gs[t,b]]>1e-06:parts.append(_o+str(t+1)+'='+fm(x[gs[t,b]]))
		if(_N,b)in gs and x[gs[_N,b]]>1e-06:parts.append('H='+fm(x[gs[_N,b]]))
		if(_e,b)in gs and x[gs[_e,b]]>1e-06:parts.append('ENS='+fm(x[gs[_e,b]]))
		out(s+_G.join(parts));lam=md.get(_A6+str(b+1),0);out('   CMS = '+fm(lam/h)+' EUR/MWh (+1 MWh en ese tramo)')
	if not S[_AF]:out(' AVISO: empate')
	out('P tecn = D(Hsup)-D(Hinf)')
def ex_param():
	d=EX;out('\n=== PARAMETRICO EXPANSION ===\n1 Precio CO2\n2 CV tecn\n3 CF tecn\n4 Coste ENS');t=aski(_AN,1,4,_R);k=aski('N. tecnologia',1,d[_t],_R)-1 if t in(2,3)else 0;a,b=sorted(uask(_AO,2,'0 600'))
	def f(p):
		e=dict(d)
		if t==1:e[_AD]=p
		elif t<4:T=list(e[_h+str(k)]);T[3-t]=p;e[_h+str(k)]=T
		else:e[_u]=p
		SIL[0]=1
		try:R,c=ex_resolver(e)
		finally:SIL[0]=0
		return R,c,tuple([x>.01 for r in R for x in r])
	P=[a+(b-a)*i/20 for i in range(21)];V=[]
	for p in P:out(' p='+fm(p));V.append(f(p))
	F=[a]
	for i in range(20):
		if V[i][2]!=V[i+1][2]:
			lo,hi=P[i],P[i+1]
			for _ in range(16):
				m=(lo+hi)/2
				if f(m)[2]==V[i][2]:lo=m
				else:hi=m
			F.append(hi)
	F.append(b);out(_AP+', '.join([fm(x,5)for x in F[1:-1]]))
	for i in range(len(F)-1):
		m=(F[i]+F[i+1])/2;R,c,s=f(m);out('--- '+fm(F[i])+_AQ+fm(F[i+1])+' (en p='+fm(m)+_j)
		for j in range(len(R)):out(_G+(_o+str(j+1)if j<d[_t]else'ENS')+_J+fm(R[j][0])+_AE+fm(R[j][1]))
		out(_AJ+fm(c));pausa()
def anual():I,r,n=uask('Inversion, tipo (0.08), anos',3,'1e6 0.08 25');out(' CF = I*r/(1-(1+r)^-n) = '+fm(I*r/(1-(1+r)**-n))+' por ano')
def ex_lineal():
	out('\n=== MONOTONA POR PUNTOS ===\nlineal: 2 puntos; escalon: 2 puntos misma h')
	def sf(d):
		S=[(_C,lambda o:aski(_AS,2,20,'2',o))]
		for k in range(d.get(_C)or 0):S.append((_F+str(k),lambda o,k=k:uask('Punto '+str(k+1)+': h MW',2,'0 40000',0,o)))
		S.append((_t,lambda o:aski(_AH,1,6,'3',o)))
		for t in range(d.get(_t)or 0):S.append((_h+str(t),lambda o,t=t:uask(_AI+str(t+1)+': CF CV [emis]',3,'120000 90',0,o,[2])))
		S+=[(_AC,lambda o:uask(_AT,1,'1000',1,o,[1])),(_S,lambda o:uask(_AU,1,_k,0,o)),('hy',lambda o:uask('Hidro: Pmax MW, MWh/ano (0 0=no)',2,'0 0',0,o))];return S
	d=EL;wiz(sf,d);n=d[_C];d[_u]=d[_AC][0];Pt=sorted([tuple(d[_F+str(k)])for k in range(n)],key=lambda q:(q[0],-q[1]));Hmax=Pt[-1][0]
	def Dh(H):
		for((a,A),(b,B))in zip(Pt,Pt[1:]):
			if a<=H<=b and b>a:return A+(B-A)*(H-a)/(b-a)
		return Pt[-1][1]
	def G(y):
		s=0
		for((a,A),(b,B))in zip(Pt,Pt[1:]):
			if A>y:c=b if B>=y else a+(A-y)/(A-B)*(b-a);s+=(A+max(B,y)-2*y)*(c-a)/2
		return s
	nt=d[_t];T=[list(d[_h+str(t)])+[0]for t in range(nt)];ens=d[_u]or _D;co=d[_S];Ph,Eh=d['hy']
	if Ph:
		lo,hi=0,Pt[0][1]
		for _ in range(60):
			L=(lo+hi)/2
			if G(L)-G(L+Ph)>Eh:lo=L
			else:hi=L
		Q=[]
		for((a,A),(b,B))in zip(Pt,Pt[1:]):
			Q.append((a,A))
			for y in(L+Ph,L):
				if B<y<A:Q.append((a+(A-y)/(A-B)*(b-a),y))
		Q.append(Pt[-1]);Pt[:]=[(h,D-min(max(D-L,0),Ph))for(h,D)in Q];out(' Hidro recorta la punta por encima de '+fm(L)+' MW')
	lines=[(T[t][0],T[t][1]+T[t][2]*co,_o+str(t+1))for t in range(nt)]
	if ens is not _D:lines.append((_I,ens,'ENS'))
	def best(H):
		bi=0;bv=1e300
		for i in range(len(lines)):
			v=lines[i][0]+lines[i][1]*H
			if v<bv-1e-09:bv=v;bi=i
		return bi
	segs=[];N=2000;prev=best(Hmax);start=Hmax
	for k in range(N,-1,-1):
		b=best(Hmax*k/N)
		if b!=prev:a=lines[prev];c=lines[b];Hc=(a[0]-c[0])/(c[1]-a[1]);segs.append((prev,Hc,start));start=Hc;prev=b
	segs.append((prev,_I,start));out('Tramos (H horas):');tf=_I;tv=_I
	for(i,H1,H2)in segs:
		y=Dh(H2)if H2<Hmax else 0;P=Dh(H1)-y;E=G(y)-G(Dh(H1))
		if i==nt:out(' ENS: H<'+fm(H2)+'  Pns = '+fm(P)+_AE+fm(E));tv+=E*ens;continue
		out(_G+lines[i][2]+_f+fm(H1)+'<H<'+fm(H2)+'  P = '+fm(P)+_AE+fm(E)+' MWh');tf+=lines[i][0]*P;tv+=lines[i][1]*E
	out(_AV+fm(tf)+_A4);out(_AW+fm(tv)+_A4);out(_AJ+fm(tf+tv)+_A4)
def umain():
	A='Primero datos (1)';out('')
	while _Y:
		try:
			out('\n===== EXPANSION =====\n1 Datos\n2 Resolver\n3 Monotona por puntos (rectas)\n4 Parametrico (datos de 1)\n5 Anualidad\n0 Volver')
			try:a=input('Opcion: ').strip()
			except EOFError:return
			if a in(_k,'s',_i):return
			if a==_R:ex_datos()
			elif a=='2':
				if _t not in EX:out(A);continue
				ex_resolver()
			elif a=='3':ex_lineal()
			elif a=='4':
				if _t not in EX:out(A);continue
				ex_param()
			elif a=='5':anual()
			pausa()
		except Quit:raise
		except(Back,Wipe):0
		except KeyboardInterrupt:out(_AR)
		except Exception as e:out('Error: '+str(e))
try:import esek_noauto;PAUSA[0]=_d
except ImportError:main()