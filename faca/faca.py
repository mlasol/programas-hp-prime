# FACA v1 - Financial and Cost Analysis - HP Prime (MicroPython)
# Tipos en % (8 = 8%). Dinero sin signo salvo TVM (convenio: entra +, sale -).
# Al pedir un dato puedes escribir operaciones: 47-35, 3/12, 1.05^10, af(8,10)
# Listas (flujos): separa con espacios: -70 10.75x10  (x10 = repetir 10 veces)
from math import log, exp, sqrt

class Salir(Exception):
    pass

class Atras(Exception):
    pass

REC = []
PLAY = None
OLD = {}
PI = [0]
EDIT = [-1]

# ---------------------------------------------------------------- utilidades
def af(r, n):
    i = r / 100.0
    return n if i == 0 else (1 - (1 + i) ** (-n)) / i

def fvaf(r, n):
    i = r / 100.0
    return n if i == 0 else ((1 + i) ** n - 1) / i

def df(r, n):
    return (1 + r / 100.0) ** (-n)

def ear(apr, m):
    return ((1 + apr / 100.0 / m) ** m - 1) * 100

NS = {'af': af, 'fvaf': fvaf, 'df': df, 'ear': ear, 'sqrt': sqrt, 'ln': log, 'exp': exp}

def num(s):
    s = s.strip().replace('^', '**')
    if '(' not in s:
        s = s.replace(',', '.')
    d = 1.0
    if s.endswith('%'):
        s = s[:-1]; d = 100.0
    return float(eval(s, NS)) / d

def lista(s):
    out = []
    for tk in s.replace(';', ' ').split():
        j = max(tk.rfind('x'), tk.rfind('X'))
        if j > 0 and tk[j + 1:].isdigit():
            v = num(tk[:j])
            for _ in range(int(tk[j + 1:])):
                out.append(v)
        else:
            out.append(num(tk))
    return out

def leer(s):
    r = input(s).strip()
    if r in ('s', 'S'):
        raise Salir()
    if r in ('e', 'E'):
        raise Atras()
    return r

def replaying(k):
    i = PI[0]
    return PLAY is not None and i < len(PLAY) and PLAY[i][0] == k and i != EDIT[0]

def ask(t, d=None, tipo='n', key=None, quiet=False):
    # tipo: n numero, p porcentaje (devuelve fraccion), l lista, o opcional (vacio=None)
    global PLAY
    k = key or t
    i = PI[0]
    def conv(r):
        if tipo == 's':
            return r
        if tipo == 'o' and r == '':
            return None
        if tipo == 'l':
            v = lista(r)
            if not v:
                raise ValueError()
            return v
        v = num(r)
        return v / 100.0 if (tipo == 'p' and not r.strip().endswith('%')) else v
    if replaying(k):
        r = PLAY[i][1]
        if not quiet:
            print('%s = %s' % (t, r if r != '' else '?'))
        PI[0] += 1
        REC.append((k, r))
        return conv(r)
    if PLAY is not None and i == EDIT[0] and i < len(PLAY):
        d = PLAY[i][1]
        print('>> CAMBIA ESTE DATO (antes %s)' % d)
    elif PLAY is not None and i < len(PLAY):
        PLAY = None
    if k in OLD and OLD[k] != '' and tipo != 's' and not (PLAY is not None and i == EDIT[0]):
        d = OLD[k]
    if tipo == 'o' and d is None:
        s = t + ' [?]'
    elif tipo == 's':
        s = t
    else:
        s = t if d is None else t + ' [' + str(d) + ']'
    while True:
        r = leer(s + ': ')
        if r == '' and d is not None and tipo != 's':
            r = str(d)
        try:
            v = conv(r)
        except Exception:
            print('Dato no valido')
            continue
        PI[0] += 1
        REC.append((k, r))
        return v

def opt(t, ops):
    k = 'op:' + t
    if replaying(k):
        v = int(ask('Opcion', 1, 'n', k, True))
        print('%s: %s' % (t, ops[v - 1]))
        return v
    print(t)
    i = 1
    for o in ops:
        print(' %d %s' % (i, o))
        i += 1
    while True:
        v = int(ask('Opcion', 1, 'n', k))
        if 1 <= v <= len(ops):
            return v
        REC.pop(); PI[0] -= 1

def YN(t):
    return opt(t, ['no', 'si']) == 2

def pausa():
    leer('-- ENTER (s=salir e=atras) --')

def z(x):
    return 0.0 if abs(x) < 1e-9 else x

def f2(x):
    return '%.2f' % x

def fp(x):
    return '%.4f%%' % (x * 100)

def P(t, x):
    print('%s = %.2f' % (t, x))

def Pp(t, x):
    print('%s = %s' % (t, fp(x)))

def npv(r, cf):
    s = 0.0
    j = 0
    for c in cf:
        s += c / (1 + r) ** j
        j += 1
    return s

def irrs(cf):
    res = []
    g = [-0.99 + 0.005 * j for j in range(400)] + [1 + 0.05 * j for j in range(181)]
    a = g[0]; fa = npv(a, cf)
    for b in g[1:]:
        fb = npv(b, cf)
        if fa == 0:
            res.append(a)
        elif fa * fb < 0:
            x, y, fx = a, b, fa
            for _ in range(80):
                m = (x + y) / 2; fm = npv(m, cf)
                if fx * fm <= 0:
                    y = m
                else:
                    x, fx = m, fm
            res.append((x + y) / 2)
        a, fa = b, fb
    return res

def payback(cf, r=0.0):
    acc = 0.0
    for j in range(len(cf)):
        v = cf[j] / (1 + r) ** j
        if acc < 0 and acc + v >= 0 and j > 0:
            return j - 1 + (-acc) / v
        acc += v
    return None

# ---------------------------------------------------------------- 1 TVM
def tvm_f(N, i, PV, PMT, FV, b):
    if i == 0:
        return PV + PMT * N + FV
    return PV * (1 + i) ** N + PMT * (1 + i * b) * ((1 + i) ** N - 1) / i + FV

def m_tvm():
    print('Convenio: lo que recibes +')
    print('lo que pagas -  (PV y PMT/FV')
    print('con signos opuestos)')
    q = opt('Calcular', ['PMT (cuota)', 'PV', 'FV', 'N (periodos)', 'I% (tipo anual)'])
    m = ask('Periodos por ano P/Y', 1)
    b = 1 if opt('Pagos', ['final (END, vencida)', 'inicio (BGN, anticipada)']) == 2 else 0
    N = ask('N (n. periodos total)') if q != 4 else 0
    I = ask('I% anual (APR)') if q != 5 else 0
    PV = ask('PV', 0) if q != 2 else 0
    PMT = ask('PMT', 0) if q != 1 else 0
    FV = ask('FV', 0) if q != 3 else 0
    i = I / 100.0 / m
    if q == 1:
        k = tvm_f(N, i, 0, 1, 0, b)
        PMT = -(tvm_f(N, i, PV, 0, FV, b)) / k
        P('PMT', PMT)
    elif q == 2:
        PV = -tvm_f(N, i, 0, PMT, FV, b) / (1 + i) ** N
        P('PV', PV)
    elif q == 3:
        FV = -tvm_f(N, i, PV, PMT, 0, b)
        P('FV', FV)
    elif q == 4:
        lo, hi = 0.0, 5000.0
        flo = tvm_f(lo, i, PV, PMT, FV, b)
        for _ in range(200):
            md = (lo + hi) / 2
            fm = tvm_f(md, i, PV, PMT, FV, b)
            if flo * fm <= 0:
                hi = md
            else:
                lo, flo = md, fm
        N = (lo + hi) / 2
        print('N = %.4f periodos' % N)
        print('  = %.4f anos' % (N / m))
        print('  (cuotas enteras: %d)' % int(N + 0.9999))
    else:
        lo, hi = -0.99, 10.0
        f = lambda x: tvm_f(N, x, PV, PMT, FV, b)
        flo = f(lo)
        g = [-0.9 + 0.01 * j for j in range(300)]
        ok = False
        a = 1e-9; fa = f(a)
        for z in g:
            if z == 0:
                continue
            fz = f(z)
            if fa * fz <= 0:
                lo, hi, flo, ok = min(a, z), max(a, z), f(min(a, z)), True
                break
            a, fa = z, fz
        if not ok:
            print('Sin solucion: revisa signos')
            return
        for _ in range(100):
            md = (lo + hi) / 2
            fm = f(md)
            if flo * fm <= 0:
                hi = md
            else:
                lo, flo = md, fm
        i = (lo + hi) / 2
        Pp('i por periodo', i)
        Pp('I% anual (APR)', i * m)
    if q != 5 and m != 1:
        Pp('i por periodo', i)
    Pp('EAR', (1 + i) ** m - 1)

# ---------------------------------------------------------------- 2 rentas
def tasa_periodo(t='Tipo anual (%)'):
    r = ask(t, None, 'p')
    m = ask('Periodos por ano', 1)
    if m != 1 and opt('Ese tipo es', ['APR (nominal)', 'EAR (efectivo)']) == 2:
        i = (1 + r) ** (1.0 / m) - 1
    else:
        i = r / m
    if m != 1:
        Pp('i periodo', i)
    return i

def m_rentas():
    C = ask('Cuota C (1er pago)')
    i = tasa_periodo()
    n = ask('N. pagos n (0=perpetua)', 0)
    g = ask('Crecimiento g (%)', 0, 'p')
    k = ask('1er pago en t =', 1)
    if n > 0:
        if g == 0:
            a = (1 - (1 + i) ** (-n)) / i
        else:
            a = (1 - ((1 + g) / (1 + i)) ** n) / (i - g)
        pv1 = C * a
        print('PV en t=0 si 1er pago en t=1')
        P(' vencida', pv1)
        P(' anticipada (x(1+i))', pv1 * (1 + i))
        if k != 1:
            P(' 1er pago t=%g' % k, pv1 / (1 + i) ** (k - 1))
        P('FV en t=n vencida', pv1 * (1 + i) ** n)
        P('FV anticipada', pv1 * (1 + i) ** (n + 1))
        if g == 0:
            print('AF=%.6f FVAF=%.6f' % (a, ((1 + i) ** n - 1) / i))
    else:
        if i <= g:
            print('r<=g: no hay valor'); return
        pv1 = C / (i - g)
        print('Perpetuidad C/(i-g)')
        P(' 1er pago t=1', pv1)
        P(' 1er pago t=0', pv1 + C)
        if k != 1:
            P(' 1er pago t=%g' % k, pv1 / (1 + i) ** (k - 1))

# ---------------------------------------------------------------- 3 tipos
def m_tipos():
    q = opt('Tipos', ['APR -> EAR', 'EAR -> APR', 'tipo de un periodo -> EAR',
                      'Fisher (real/nominal)', 'Tasa media (PV->FV en n)', 'Comparar 2 APR'])
    if q == 1:
        a = ask('APR (%)'); m = ask('Capitalizaciones/ano (0=continua)', 12)
        if m == 0:
            Pp('EAR', exp(a / 100.0) - 1)
        else:
            Pp('EAR', (1 + a / 100.0 / m) ** m - 1)
            Pp('i periodo', a / 100.0 / m)
    elif q == 2:
        e = ask('EAR (%)'); m = ask('Capitalizaciones/ano (0=continua)', 12)
        if m == 0:
            Pp('APR', log(1 + e / 100.0))
        else:
            ip = (1 + e / 100.0) ** (1.0 / m) - 1
            Pp('i periodo', ip)
            Pp('APR = i x m', ip * m)
    elif q == 3:
        ip = ask('Interes del periodo (%)', None, 'p')
        m = ask('Periodos en un ano (2 sem=26)', 26)
        Pp('EAR', (1 + ip) ** m - 1)
        Pp('APR', ip * m)
    elif q == 4:
        s = opt('Tengo', ['nominal y inflacion', 'real y inflacion'])
        if s == 1:
            R = ask('Nominal (%)', None, 'p'); h = ask('Inflacion (%)', None, 'p')
            Pp('Real exacto (1+R)/(1+h)-1', (1 + R) / (1 + h) - 1)
            Pp('Real aprox R-h', R - h)
        else:
            r = ask('Real (%)', None, 'p'); h = ask('Inflacion (%)', None, 'p')
            Pp('Nominal exacto', (1 + r) * (1 + h) - 1)
            Pp('Nominal aprox r+h', r + h)
    elif q == 5:
        a = ask('Valor inicial'); b = ask('Valor final'); n = ask('Anos entre ambos')
        g = (b / a) ** (1.0 / n) - 1
        Pp('Tasa media anual', g)
        h = ask('Proyectar k anos mas (0=no)', 0)
        if h:
            d = ask('Redondear tasa a dec. (-1=no)', -1)
            if d >= 0:
                g = round(g * 100, int(d)) / 100.0
                Pp('tasa usada', g)
            P('Valor tras %g anos' % h, b * (1 + g) ** h)
    else:
        for j in (1, 2):
            a = ask('APR %d (%%)' % j); m = ask('Capitalizaciones/ano %d' % j)
            Pp('EAR %d' % j, (1 + a / 100.0 / m) ** m - 1)
        print('Prestamo: mejor menor EAR')
        print('Deposito: mejor mayor EAR')

# ---------------------------------------------------------------- 4 prestamos
def cuota(B, i, n):
    return B * i / (1 - (1 + i) ** (-n)) if i else B / n

def m_prestamo():
    q = opt('Calcular', ['cuota, saldo, intereses', 'n. de cuotas (dada cuota)', 'amortizacion constante'])
    B = ask('Principal prestado')
    a = ask('APR (%)'); m = ask('Pagos por ano', 1)
    i = a / 100.0 / m
    if q == 2:
        C = ask('Cuota')
        if C <= B * i:
            print('La cuota no cubre intereses'); return
        n = -log(1 - i * B / C) / log(1 + i)
        print('n = %.4f cuotas (%.3f anos)' % (n, n / m)); return
    n = ask('N. total de cuotas (anos x %g)' % m)
    if q == 3:
        A = B / n
        P('Amortizacion fija', A)
        P('Cuota 1 (int+amort)', A + B * i)
        k = ask('Cuota k a analizar', 1)
        s = B - A * (k - 1)
        P('Interes cuota k', s * i); P('Cuota k', A + s * i); P('Saldo tras k', s - A)
        return
    C = cuota(B, i, n)
    P('Cuota', C)
    P('Intereses totales', C * n - B)
    if m != 1:
        Pp('i periodo', i)
    while True:
        k = ask('Cuota k (0=fin)', 0)
        if k <= 0:
            break
        s0 = C * af(i * 100, n - k + 1)
        it = s0 * i
        P('Saldo antes cuota k', s0)
        P('Interes cuota k', it)
        P('Amortiz. cuota k', C - it)
        print('  %% interes %.2f%% / amort %.2f%%' % (it / C * 100, (C - it) / C * 100))
        P('Saldo tras cuota k', C * af(i * 100, n - k))
        P('Interes acumulado 1..k', C * k - (B - C * af(i * 100, n - k)))
    if YN('Cambio de tipo/frecuencia tras k cuotas?'):
        k = ask('k cuotas pagadas')
        s = C * af(i * 100, n - k)
        P('Saldo pendiente', s)
        a2 = ask('Nuevo APR (%)'); m2 = ask('Nuevos pagos/ano', 12)
        n2 = ask('Cuotas restantes (anos x m)')
        P('Nueva cuota', cuota(s, a2 / 100.0 / m2, n2))

# ---------------------------------------------------------------- 5 dos fases
def m_fases():
    print('FASE 2: lo que quieres cobrar')
    t2 = opt('Objetivo', ['renta n pagos', 'perpetuidad (con g)', 'capital fijo X'])
    if t2 == 3:
        X = ask('Capital X necesario en T')
    else:
        W = ask('Renta por pago W')
        i2 = tasa_periodo('Tipo fase 2 (%)')
        g = 0.0
        if t2 == 2:
            g = ask('Crecimiento g (%)', 0, 'p')
        adj = YN('W en euros de hoy (ajustar inflacion)?')
        if adj:
            h = ask('Inflacion (%)', None, 'p'); T = ask('Anos hasta T')
            W = W * (1 + h) ** T
            P('W en T', W)
        ant = opt('1er cobro', ['un periodo despues de T (vencida)', 'en T (anticipada)']) == 2
        if t2 == 1:
            n2 = ask('N. cobros')
            X = W * (1 - (1 + i2) ** (-n2)) / i2
            if ant:
                X = X * (1 + i2)
        else:
            W1 = W * (1 + g) if (adj and not ant) else W
            if adj and not ant:
                P('1er cobro W(1+g)', W1)
            X = W1 / (i2 - g)
            if ant:
                X = X * (1 + i2)
    P('Necesitas en T', X)
    print('FASE 1: ahorro hasta T')
    i1 = tasa_periodo('Tipo fase 1 (%)')
    n1 = ask('N. aportaciones')
    S0 = ask('Ahorro inicial hoy', 0)
    b = 1 if opt('Aportaciones', ['al final (vencida)', 'desde hoy (anticipada)']) == 2 else 0
    fv = ((1 + i1) ** n1 - 1) / i1 * (1 + i1) ** b
    falta = X - S0 * (1 + i1) ** n1
    P('Aportacion por periodo', falta / fv)
    print('FVAF=%.6f' % fv)
    P('PV hoy de X', X / (1 + i1) ** n1)

# ---------------------------------------------------------------- 6 VAN/TIR
def analiza(cf, r, rr):
    n = len(cf) - 1
    v = npv(r, cf)
    P('NPV', v)
    ir = irrs(cf)
    if not ir:
        print('IRR: no existe')
    for x in ir:
        Pp('IRR', x)
    if len(ir) > 1:
        print('(flujos no convencionales)')
    inv = -sum([c / (1 + r) ** j for j, c in enumerate(cf) if c < 0])
    pos = sum([c / (1 + r) ** j for j, c in enumerate(cf) if c > 0])
    if inv > 0:
        print('PI = %.4f (PV entradas/inv)' % (pos / inv))
        if cf[0] < 0:
            print('PI clase = %.4f (PV CF1..n/|CF0|)' % (npv(r, [0] + cf[1:]) / -cf[0]))
    pb = payback(cf)
    print('Payback = %s' % ('nunca' if pb is None else '%.4f' % pb))
    pb = payback(cf, r)
    print('Payback desc. = %s' % ('nunca' if pb is None else '%.4f' % pb))
    if n > 0:
        fvp = sum([c * (1 + rr) ** (n - j) for j, c in enumerate(cf) if c > 0])
        pvn = -sum([c / (1 + r) ** j for j, c in enumerate(cf) if c < 0])
        if pvn > 0 and fvp > 0:
            Pp('MIRR', (fvp / pvn) ** (1.0 / n) - 1)
        P('AEC (NPV/AF)', v / af(r * 100, n))
    return v, ir

def m_van():
    q = opt('Flujos', ['VAN, TIR, payback, PI', 'Capital limitado (combinar)'])
    if q == 2:
        Bt = ask('Presupuesto hoy')
        k = int(ask('N. proyectos'))
        I = []; V = []
        for j in range(k):
            x = ask('Proy %d: inversion y NPV' % (j + 1), None, 'l')
            I.append(abs(x[0])); V.append(x[1])
            print('  PI = %.3f' % ((x[1] + abs(x[0])) / abs(x[0])))
        best = (-1e99, 0)
        for mask in range(1, 2 ** k):
            ti = sum([I[j] for j in range(k) if mask >> j & 1])
            tv = sum([V[j] for j in range(k) if mask >> j & 1])
            if ti <= Bt and tv > best[0]:
                best = (tv, mask)
        print('Mejor combinacion:')
        print(' ' + ' '.join([str(j + 1) for j in range(k) if best[1] >> j & 1]))
        P(' NPV total', best[0])
        print('(si NPV dado es PV entradas,')
        print(' resta la inversion antes)')
        return
    r = ask('Tasa descuento r (%)', None, 'p')
    rr = ask('Tasa reinversion MIRR (%)', r * 100, 'p')
    res = []
    while True:
        cf = ask('CF0 CF1 ... CFn', None, 'l')
        res.append((cf, analiza(cf, r, rr)))
        if not YN('Otro proyecto para comparar?'):
            break
    if len(res) > 1:
        print('--- Resumen ---')
        for j in range(len(res)):
            v, ir = res[j][1]
            print('P%d NPV %.2f IRR %s' % (j + 1, v, fp(ir[0]) if ir else '-'))
        a, b = res[0][0], res[1][0]
        L = max(len(a), len(b))
        d = [(a[j] if j < len(a) else 0) - (b[j] if j < len(b) else 0) for j in range(L)]
        for x in irrs(d):
            Pp('Cruce NPV P1=P2 en r', x)

# ---------------------------------------------------------------- 7 proyecto
def m_proyecto():
    I = ask('Inversion CAPEX en t=0')
    op = 0.0
    if YN('Coste de oportunidad (activo propio)?'):
        S = ask('Valor de mercado hoy'); BV = ask('Valor contable', 0)
        t0 = ask('Impuesto (%)', None, 'p')
        op = S - t0 * (S - BV)
        P('Coste oport. tras impuestos', op)
    n = int(ask('Anos del proyecto n'))
    L = ask('Anos de amortizacion fiscal', n)
    VR = ask('Valor residual contable', 0)
    md = opt('Depreciacion', ['lineal', 'lista % (MACRS)'])
    if md == 1:
        D = [(I - VR) / L if j <= L else 0 for j in range(1, n + 1)]
    else:
        pl = ask('% por ano (lista)', None, 'l')
        D = [I * (pl[j - 1] / 100.0 if j <= len(pl) else 0) for j in range(1, n + 1)]
    tp = opt('Dato operativo', ['EBITDA (ventas-costes)', 'EBIT', 'Ventas y costes aparte'])
    if tp == 3:
        Vt = ask('Ventas (valor o lista)', None, 'l')
        Ct = ask('Costes CV+CF (valor o lista)', None, 'l')
        ex = lambda v, j: v[j - 1] if len(v) >= j else v[-1]
        E = [ex(Vt, j) - ex(Ct, j) for j in range(1, n + 1)]
    else:
        x = ask('Valor (o lista por ano)', None, 'l')
        E = [x[j - 1] if len(x) >= j else x[-1] for j in range(1, n + 1)]
        if tp == 2:
            E = [E[j] + D[j] for j in range(n)]
        Vt = None
    t = ask('Impuesto sociedades (%)', None, 'p')
    nw = opt('Capital circulante NWC', ['no hay', 'importe fijo', '% de ventas', 'dias de ventas', 'lista de niveles'])
    lv = [0.0] * (n + 1)   # nivel de NWC necesario para ventas del ano j (j=1..n)
    if nw == 2:
        x = ask('NWC necesario')
        lv = [x] * (n + 1)
    elif nw in (3, 4):
        if Vt is None:
            Vt = ask('Ventas (valor o lista)', None, 'l')
        if nw == 3:
            f = ask('% de ventas', None, 'p')
        else:
            f = ask('Dias', 60) / ask('Dias del ano', 360)
        lv = [0.0] + [f * (Vt[j - 1] if len(Vt) >= j else Vt[-1]) for j in range(1, n + 1)]
    elif nw == 5:
        x = ask('Nivel NWC t=0..n-1', None, 'l')
        lv = x
    W = [0.0] * (n + 1)   # inversion en NWC en cada fecha
    if nw == 2:
        W[0] = lv[0]
    elif nw in (3, 4):
        ini = opt('Se invierte', ['al inicio (t-1)', 'en el mismo ano t']) == 1
        if ini:
            nivel = [lv[j + 1] for j in range(n)] + [0.0]
        else:
            nivel = [0.0] + [lv[j] for j in range(1, n + 1)]
        prev = 0.0
        for j in range(n + 1):
            W[j] = nivel[j] - prev
            prev = nivel[j]
    elif nw == 5:
        prev = 0.0
        for j in range(n + 1):
            x = lv[j] if j < len(lv) else 0.0
            W[j] = x - prev
            prev = x
    if nw in (2, 3, 4, 5):
        s = sum(W)
        W[n] -= s     # se recupera todo al final
    S = ask('Venta del activo al final', 0)
    BVn = I - sum(D)
    vs = S - t * (S - BVn)
    r = ask('Tasa descuento r (%)', None, 'p')
    cf = [-I - op - W[0]]
    print('t  OCF   dNWC   NCS   FCF')
    print('0 0 %.2f %.2f %.2f' % (z(-W[0]), -I - op, cf[0]))
    for j in range(1, n + 1):
        ebit = E[j - 1] - D[j - 1]
        ocf = ebit * (1 - t) + D[j - 1]
        ncs = vs if j == n else 0.0
        c = ocf - W[j] + ncs
        cf.append(c)
        print('%d %.2f %.2f %.2f %.2f' % (j, ocf, z(-W[j]), ncs, c))
    print('Dep=%.2f  BV fin=%.2f' % (D[0], BVn))
    if S or BVn:
        P('Venta neta S-t(S-BV)', vs)
    pausa()
    analiza(cf, r, r)

# ---------------------------------------------------------------- 8 riesgo proyecto
def m_breakeven():
    q = opt('Riesgo', ['Break-even (contable/caja/fin.)', 'DOL', 'NPV esperado / escenarios'])
    if q == 3:
        k = int(ask('N. escenarios', 2))
        E = 0.0; E2 = 0.0; ps = 0.0
        for j in range(k):
            p = ask('Prob. esc %d (%%)' % (j + 1), None, 'p')
            v = ask('NPV esc %d (vale -30+5*af(7.7,10))' % (j + 1))
            E += p * v; E2 += p * v * v; ps += p
        P('NPV esperado', E)
        P('Desv. tipica', sqrt(max(E2 - E * E, 0)))
        if abs(ps - 1) > 1e-6:
            print('OJO: probs suman %.4f' % ps)
        return
    Pr = ask('Precio unitario P'); v = ask('Coste variable unit. v')
    FC = ask('Costes fijos FC (sin dep)')
    Dp = ask('Depreciacion anual', 0)
    if q == 2:
        Q = ask('Cantidad Q')
        ocf = (Pr - v) * Q - FC
        ebit = ocf - Dp
        P('OCF (sin imp.)', ocf); P('EBIT', ebit)
        if ebit:
            print('DOL clase 1+(FC+D)/EBIT')
            print('  = %.4f' % (1 + (FC + Dp) / ebit))
        print('(Ross 1+FC/OCF = %.4f)' % (1 + FC / ocf))
        return
    mg = Pr - v
    print('Q contable=(FC+D)/(P-v)')
    print('  = %.4f' % ((FC + Dp) / mg))
    print('Q caja=FC/(P-v) = %.4f' % (FC / mg))
    if YN('Break-even financiero?'):
        I = ask('Inversion'); n = ask('Anos'); r = ask('r (%)')
        t = ask('Impuesto (%)', 0, 'p')
        oc = I / af(r, n)
        P('OCF necesario (EAC)', oc)
        Q = (FC + Dp + (oc - Dp) / (1 - t)) / mg
        print('Q NPV=0 = %.4f' % Q)
        if t:
            print('Q fin. sin imp = %.4f' % ((FC + oc) / mg))

# ---------------------------------------------------------------- 9 estados
def m_estados():
    q = opt('Estados', ['OCF, NCS, CFFA (P&G)', 'Balance empresa nueva'])
    if q == 2:
        return m_nueva()
    S = ask('Ventas', 0); C = ask('COGS', 0); F = ask('Otros costes (fijos, SG&A)', 0)
    D = ask('Depreciacion', 0); I = ask('Intereses', 0); t = ask('Impuesto (%)', None, 'p')
    ebit = S - C - F - D
    ebt = ebit - I
    tx = t * ebt if ebt > 0 else 0.0
    ni = ebt - tx
    P('EBITDA', ebit + D); P('EBIT', ebit); P('EBT', ebt); P('Impuestos', tx); P('Net income', ni)
    ocf = ebit + D - tx
    P('OCF=EBIT+D-Tax', ocf)
    print('(OCF proyecto EBIT(1-t)+D = %.2f)' % (ebit * (1 - t) + D))
    a = ask('NFA inicial (neto)', 0, 'o')
    ncs = 0.0
    if a is not None:
        b = ask('NFA final (neto)')
        ncs = b - a + D
        P('NCS=NFAf-NFAi+D', ncs)
    a = ask('NWC inicial', None, 'o')
    dn = 0.0
    if a is not None:
        dn = ask('NWC final') - a
        P('Incremento NWC', dn)
    P('CFFA=OCF-NCS-dNWC', ocf - ncs - dn)
    if YN('CF a acreedores y accionistas?'):
        nd = ask('Nueva deuda neta (emitida-devuelta)', 0)
        dv = ask('Dividendos', 0); ne = ask('Nuevas acciones netas', 0)
        P('CF acreedores=Int-ndeuda', I - nd)
        P('CF accionistas=Div-nacc', dv - ne)
        P('Suma (=CFFA)', I - nd + dv - ne)

def m_nueva():
    Cj = 0.0; Inv = 0.0; Cl = 0.0; AF = 0.0; Pr = 0.0; LP = 0.0; E = 0.0
    E = ask('Capital emitido (acciones x precio)')
    Cj = E
    while True:
        q = opt('Operacion', ['comprar inventario', 'comprar activo fijo', 'vender a credito',
                              'vender al contado', 'pedir prestamo LP', 'fin'])
        if q == 6:
            break
        if q in (1, 2):
            T = ask('Importe total'); c = ask('Pagado al contado', T)
            Cj -= c
            if q == 1:
                Inv += T; Pr += T - c
            else:
                AF += T; LP += T - c
        elif q in (3, 4):
            V = ask('Precio de venta'); cs = ask('Coste de lo vendido')
            Inv -= cs; E += V - cs
            if q == 3:
                Cl += V
            else:
                Cj += V
        else:
            x = ask('Importe'); Cj += x; LP += x
    CA = Cj + Inv + Cl; TA = CA + AF; CL = Pr
    print('Caja %.2f Inv %.2f Cli %.2f' % (Cj, Inv, Cl))
    print('AF %.2f  TA %.2f' % (AF, TA))
    print('E %.2f LP %.2f Prov %.2f' % (E, LP, Pr))
    if CL:
        print('Current %.4f Quick %.4f' % (CA / CL, (CA - Inv) / CL))
        print('Cash ratio %.4f' % (Cj / CL))
    print('NWC = %.2f  EM = %.4f' % (CA - CL, TA / E))
    print('Deuda total/TA = %s' % fp((LP + CL) / TA))
    print('%% TA: AF %s CA %s' % (fp(AF / TA), fp(CA / TA)))
    print('Caja %s Inv %s' % (fp(Cj / TA), fp(Inv / TA)))
    print('E %s LP %s CL %s' % (fp(E / TA), fp(LP / TA), fp(CL / TA)))

# ---------------------------------------------------------------- 10 ratios
V = ['AFbruto', 'AmortAcum', 'ActNoCorr', 'Inventario', 'Clientes', 'Caja', 'OtrosAC', 'ActCorr',
     'ActTotal', 'Capital+Res', 'NetIncome', 'Equity', 'PasNoCorr', 'DeudaCP', 'Proveed', 'Accrued',
     'PasCorr', 'PasTotal', 'Ventas', 'COGS', 'MargBruto', 'Opex', 'EBITDA', 'Dep', 'EBIT', 'Interes',
     'EBT', 'Impuesto', 't%', 'Current', 'Quick', 'CashRat', 'RotInv', 'DiasInv', 'RotCli', 'DiasCli',
     'TAT', 'PM%', 'ROA%', 'ROE%', 'EM', 'Deuda/TA%', 'D/E', 'TIE', 'CashCov', 'NWC', 'MB%',
     'EBITDA%', 'NAcc', 'Precio', 'EPS', 'PER', 'MktCap', 'M/B', 'BVPS', 'DeudaNeta', 'DeudaFin',
     'EV', 'EV/EBITDA', 'E/TA', 'QuickNum', 'UNO', 'DiasAno']
PCT = ('t%', 'PM%', 'ROA%', 'ROE%', 'Deuda/TA%', 'MB%', 'EBITDA%', 'E/TA')
def ix(n):
    return V.index(n)
RS = [('s', 'AFbruto', ['ActNoCorr', 'AmortAcum']),
      ('s', 'ActCorr', ['Inventario', 'Clientes', 'Caja', 'OtrosAC']),
      ('s', 'ActTotal', ['ActNoCorr', 'ActCorr']),
      ('s', 'Equity', ['Capital+Res', 'NetIncome']),
      ('s', 'PasCorr', ['DeudaCP', 'Proveed', 'Accrued']),
      ('s', 'PasTotal', ['PasNoCorr', 'PasCorr']),
      ('s', 'ActTotal', ['Equity', 'PasTotal']),
      ('s', 'ActCorr', ['QuickNum', 'Inventario']),
      ('s', 'Ventas', ['MargBruto', 'COGS']),
      ('s', 'MargBruto', ['EBITDA', 'Opex']),
      ('s', 'EBITDA', ['EBIT', 'Dep']),
      ('s', 'EBIT', ['EBT', 'Interes']),
      ('s', 'EBT', ['NetIncome', 'Impuesto']),
      ('s', 'ActCorr', ['NWC', 'PasCorr']),
      ('s', 'DeudaFin', ['PasNoCorr', 'DeudaCP']),
      ('s', 'DeudaFin', ['DeudaNeta', 'Caja']),
      ('s', 'EV', ['MktCap', 'DeudaNeta']),
      ('s', 'UNO', ['Deuda/TA%', 'E/TA']),
      ('s', 'EM', ['UNO', 'D/E']),
      ('p', 'Impuesto', 't%', 'EBT'),
      ('p', 'ActCorr', 'Current', 'PasCorr'),
      ('p', 'QuickNum', 'Quick', 'PasCorr'),
      ('p', 'Caja', 'CashRat', 'PasCorr'),
      ('p', 'COGS', 'RotInv', 'Inventario'),
      ('p', 'DiasAno', 'DiasInv', 'RotInv'),
      ('p', 'Ventas', 'RotCli', 'Clientes'),
      ('p', 'DiasAno', 'DiasCli', 'RotCli'),
      ('p', 'Ventas', 'TAT', 'ActTotal'),
      ('p', 'NetIncome', 'PM%', 'Ventas'),
      ('p', 'NetIncome', 'ROA%', 'ActTotal'),
      ('p', 'NetIncome', 'ROE%', 'Equity'),
      ('p', 'ActTotal', 'EM', 'Equity'),
      ('p', 'PasTotal', 'Deuda/TA%', 'ActTotal'),
      ('p', 'PasTotal', 'D/E', 'Equity'),
      ('p', 'Equity', 'E/TA', 'ActTotal'),
      ('p', 'UNO', 'E/TA', 'EM'),
      ('p', 'ROA%', 'PM%', 'TAT'),
      ('p', 'ROE%', 'ROA%', 'EM'),
      ('p', 'EBIT', 'TIE', 'Interes'),
      ('p', 'EBITDA', 'CashCov', 'Interes'),
      ('p', 'MargBruto', 'MB%', 'Ventas'),
      ('p', 'EBITDA', 'EBITDA%', 'Ventas'),
      ('p', 'NetIncome', 'EPS', 'NAcc'),
      ('p', 'Precio', 'PER', 'EPS'),
      ('p', 'MktCap', 'Precio', 'NAcc'),
      ('p', 'Equity', 'BVPS', 'NAcc'),
      ('p', 'Precio', 'M/B', 'BVPS'),
      ('p', 'MktCap', 'M/B', 'Equity'),
      ('p', 'EV', 'EV/EBITDA', 'EBITDA')]

def resolver(X):
    ch = True
    warn = []
    while ch:
        ch = False
        for R in RS:
            if R[0] == 's':
                ks = [R[1]] + R[2]
                u = [k for k in ks if X[ix(k)] is None]
                if len(u) == 1:
                    k = u[0]
                    sp = sum([X[ix(q)] for q in R[2] if q != k])
                    X[ix(k)] = sp if k == R[1] else X[ix(R[1])] - sp
                    ch = True
                elif not u:
                    a = X[ix(R[1])]; b = sum([X[ix(q)] for q in R[2]])
                    if abs(a - b) > 0.01 * max(abs(a), abs(b), 1e-9) and R not in warn:
                        warn.append(R)
            else:
                a, b, c = X[ix(R[1])], X[ix(R[2])], X[ix(R[3])]
                u = [z for z in (a, b, c) if z is None]
                if len(u) == 1:
                    if a is None:
                        X[ix(R[1])] = b * c
                    elif b is None and c:
                        X[ix(R[2])] = a / c
                    elif c is None and b:
                        X[ix(R[3])] = a / b
                    else:
                        continue
                    ch = True
                elif not u:
                    if abs(a - b * c) > 0.01 * max(abs(a), 1e-9) and R not in warn:
                        warn.append(R)
    return warn

def m_ratios():
    X = [None] * len(V)
    X[ix('UNO')] = 1.0
    X[ix('OtrosAC')] = 0.0
    X[ix('DiasAno')] = ask('Dias del ano', 365)
    print('Datos: escribe "n valor"')
    print('% (ROE, t...): 26 = 26%')
    print('ratio dado en %: 43.5%')
    print('ENTER vacio = calcular')
    print('0 = ver lista de codigos')
    dado = []
    while True:
        s = ask('n valor', None, 's', 'dato')
        if s == '':
            break
        if s.strip() == '0':
            for j in range(0, 60, 3):
                print(' '.join(['%d %s' % (k + 1, V[k]) for k in range(j, min(j + 3, 60))]))
            continue
        p = s.split()
        try:
            k = int(p[0]) - 1
            x = num(p[1])
            if V[k] in PCT and not p[1].endswith('%'):
                x = x / 100.0
            X[k] = x
            dado.append(k)
            print(' %s = %s' % (V[k], p[1]))
        except Exception:
            print('Formato: 12 2972.5')
    w = resolver(X)
    j = 0
    for k in range(len(V)):
        if X[k] is None or V[k] in ('UNO', 'QuickNum', 'DiasAno') or (V[k] == 'OtrosAC' and X[k] == 0):
            continue
        x = X[k] * 100 if V[k] in PCT else X[k]
        print('%s%s=%.4f' % (V[k], '' if k in dado else '*', x))
        j += 1
        if j % 9 == 0:
            pausa()
    print('(* = calculado)')
    falta = [V[k] for k in (ix('ROE%'), ix('ROA%'), ix('PM%'), ix('TAT'), ix('NetIncome')) if X[k] is None]
    if falta:
        print('No sale: ' + ' '.join(falta))
    for R in w:
        print('OJO no cuadra: ' + R[1])

# ---------------------------------------------------------------- 11 impuestos
US = [(50000, 15), (75000, 25), (100000, 34), (335000, 39), (10000000, 34), (15000000, 35), (18333333, 38), (0, 35)]

def m_impuestos():
    q = opt('Tabla', ['escribir tramos', 'EEUU (Ross, 15-39%)'])
    if q == 2:
        T = US
    else:
        k = int(ask('N. tramos'))
        T = []
        for j in range(k):
            x = ask('Tramo %d: hasta y tipo%% (0=sin limite)' % (j + 1), None, 'l')
            T.append((x[0], x[1]))
    B = ask('Base imponible')
    tax = 0.0; lo = 0.0; mg = 0
    for lim, rt in T:
        hi = lim if lim > 0 else 1e99
        if B > lo:
            tax += (min(B, hi) - lo) * rt / 100.0
            mg = rt
        lo = hi
    P('Impuesto', tax)
    print('Tipo medio = %.4f%%' % (tax / B * 100))
    print('Tipo marginal = %g%%' % mg)

# ---------------------------------------------------------------- 12 bonos
def bprice(F, c, N, y, m):
    i = y / m
    C = F * c / m
    n = N * m
    return C * af(i * 100, n) + F * (1 + i) ** (-n)

def m_bonos():
    q = opt('Bonos', ['Precio', 'YTM dado precio', 'Comprar y vender (HPR, cambio precio)'])
    F = ask('Nominal', 1000); c = ask('Cupon anual (%)', None, 'p')
    m = ask('Cupones por ano', 1)
    if q == 1:
        N = ask('Anos que quedan'); y = ask('YTM (%)', None, 'p')
        p = bprice(F, c, N, y, m)
        P('Precio', p)
        print('%% nominal = %.4f' % (p / F * 100))
        Pp('Current yield', F * c / p)
        print('sobre par' if p > F + 1e-9 else ('bajo par' if p < F - 1e-9 else 'a la par'))
        print('(+cupon si cobras hoy: %.2f)' % (p + F * c / m))
    elif q == 2:
        N = ask('Anos que quedan'); p = ask('Precio')
        lo, hi = -0.5, 2.0
        for _ in range(100):
            md = (lo + hi) / 2
            if bprice(F, c, N, md, m) > p:
                lo = md
            else:
                hi = md
        y = (lo + hi) / 2
        Pp('YTM (anual, APR)', y)
        Pp('EAR', (1 + y / m) ** m - 1)
        Pp('Current yield', F * c / p)
    else:
        N0 = ask('Vida al comprar (anos)')
        if opt('Compra', ['a un precio', 'a una YTM']) == 1:
            p0 = ask('Precio de compra')
        else:
            p0 = bprice(F, c, N0, ask('YTM compra (%)', None, 'p'), m)
            P('Precio compra', p0)
        k = ask('Anos hasta la venta')
        y1 = ask('YTM al vender (%)', None, 'p')
        p1 = bprice(F, c, N0 - k, y1, m)
        P('Precio venta (quedan %g)' % (N0 - k), p1)
        P('Cambio de precio', p1 - p0)
        cup = F * c * k
        P('Cupones cobrados', cup)
        P('Venta + cupon del ano', p1 + F * c / m)
        h = (p1 + cup - p0) / p0
        Pp('HPR total', h)
        if k > 0:
            Pp('HPR anual (sin reinv.)', (1 + h) ** (1.0 / k) - 1)

# ---------------------------------------------------------------- 13 acciones
def m_acciones():
    q = opt('Acciones', ['Gordon (P, k o g)', 'Varias etapas', 'Preferente / perpetuidad',
                         'Un periodo (D1+P1)', 'g=ROE*b y PVGO'])
    if q == 1:
        b = opt('Busco', ['precio P0', 'rentab. k', 'crecimiento g'])
        d = opt('Dividendo', ['D0 (ya pagado)', 'D1 (proximo)'])
        D = ask('Dividendo')
        if b == 1:
            g = ask('g (%)', None, 'p'); k = ask('k (%)', None, 'p')
            D1 = D * (1 + g) if d == 1 else D
            P0 = D1 / (k - g)
        elif b == 2:
            g = ask('g (%)', None, 'p'); P0 = ask('Precio P0')
            D1 = D * (1 + g) if d == 1 else D
            k = D1 / P0 + g
            Pp('k = D1/P0 + g', k)
        else:
            k = ask('k (%)', None, 'p'); P0 = ask('Precio P0')
            if d == 1:
                g = (k * P0 - D) / (P0 + D)
            else:
                g = k - D / P0
            D1 = D * (1 + g) if d == 1 else D
            Pp('g', g)
        P('D1', D1); P('P0', P0)
        Pp('Div. yield D1/P0', D1 / P0)
        Pp('Ganancia capital (=g)', g)
        t = ask('Precio en el ano t (0=no)', 0)
        if t:
            Pt = P0 * (1 + g) ** t
            P('Pt=D(t+1)/(k-g)', Pt)
            P('Ganancia Pt-P0', Pt - P0)
    elif q == 2:
        md = opt('Dividendos', ['D0 y crecimientos', 'lista D1..DN'])
        if md == 1:
            D = ask('D0'); gs = ask('g de cada ano % (lista)', None, 'l')
            Ds = []
            for x in gs:
                D = D * (1 + x / 100.0); Ds.append(D)
        else:
            Ds = ask('D1 ... DN', None, 'l')
        g = ask('g a largo plazo (%)', None, 'p'); k = ask('k (%)', None, 'p')
        N = len(Ds)
        PN = Ds[-1] * (1 + g) / (k - g)
        pv = 0.0
        for j in range(N):
            print('D%d = %.4f' % (j + 1, Ds[j]))
            pv += Ds[j] / (1 + k) ** (j + 1)
        P('P%d = D%d/(k-g)' % (N, N + 1), PN)
        P('PV dividendos', pv)
        P('PV de P%d' % N, PN / (1 + k) ** N)
        P('P0', pv + PN / (1 + k) ** N)
    elif q == 3:
        D = ask('Dividendo por pago')
        i = tasa_periodo('k anual (%)')
        P('Precio D/k', D / i)
    elif q == 4:
        D = ask('D1'); P1 = ask('P1 (precio al vender)')
        k = ask('k (%) (vacio=calcular)', None, 'o')
        if k is None:
            P0 = ask('P0')
            Pp('k = (D1+P1)/P0-1', (D + P1) / P0 - 1)
        else:
            P('P0=(D1+P1)/(1+k)', (D + P1) / (1 + k / 100.0))
    else:
        E1 = ask('EPS proximo ano'); b = ask('Retencion b (%) (1-payout)', None, 'p')
        roe = ask('ROE (%)', None, 'p'); k = ask('k (%)', None, 'p')
        g = roe * b
        Pp('g = ROE x b', g)
        D1 = E1 * (1 - b)
        P0 = D1 / (k - g)
        P('D1', D1); P('P0', P0)
        P('Valor sin crecer EPS/k', E1 / k)
        P('PVGO', P0 - E1 / k)
        print('PER = %.4f' % (P0 / E1))

# ---------------------------------------------------------------- 14 riesgo
def m_riesgo():
    q = opt('Riesgo', ['CAPM (deja 1 vacio)', 'WACC', 'Beta: desapalancar/apalancar',
                       'Cartera E[r], beta, sigma', 'Escenarios E[r] y sigma', 'Sharpe/Treynor'])
    if q == 1:
        print('Vacio (ENTER) = lo que buscas')
        rf = ask('rf (%)', None, 'o'); b = ask('Beta', None, 'o')
        if opt('Mercado', ['Rm (rentab. mercado)', 'prima Rm-rf']) == 1:
            rm = ask('Rm (%)', None, 'o'); mrp = None if rm is None or rf is None else rm - rf
        else:
            mrp = ask('Prima mercado (%)', None, 'o'); rm = None
        k = ask('k = E[r] (%)', None, 'o')
        if k is None:
            k = rf + b * mrp
        elif b is None:
            b = (k - rf) / mrp
        elif rf is None:
            if rm is not None:
                rf = (k - b * rm) / (1 - b)
            else:
                rf = k - b * mrp
            mrp = mrp if mrp is not None else rm - rf
        elif mrp is None:
            mrp = (k - rf) / b
        print('k = %.4f%%  beta = %.4f' % (k, b))
        print('rf = %.4f%%  prima = %.4f%%' % (rf, mrp))
        print('Rm = %.4f%%' % (rf + mrp))
        print('Prima de la accion b(Rm-rf)')
        print('  = %.4f%%' % (b * mrp))
    elif q == 2:
        md = opt('Pesos', ['valores E, D (y P)', 'pesos % E y D', 'ratio D/E'])
        if md == 1:
            E = ask('E (valor mercado)'); D = ask('D'); Pf = ask('Preferentes', 0)
        elif md == 2:
            E = ask('E (%)'); D = ask('D (%)'); Pf = ask('Preferentes (%)', 0)
        else:
            de = ask('D/E'); E = 1.0; D = de; Pf = 0.0
        Vv = E + D + Pf
        ke = ask('ke (%) (vale 1+1.2*5)')
        kd = ask('kd (%)'); t = ask('Impuesto (%)', None, 'p')
        kp = ask('kp (%)', 0) if Pf else 0
        w = (E * ke + D * kd * (1 - t) + Pf * kp) / Vv
        print('E/V=%.4f D/V=%.4f' % (E / Vv, D / Vv))
        print('kd neto = %.4f%%' % (kd * (1 - t)))
        print('WACC = %.4f%%' % w)
    elif q == 3:
        bl = ask('Beta apalancada actual'); de = ask('D/E actual')
        t = ask('Impuesto (%) (0=sin)', None, 'p')
        bu = bl / (1 + (1 - t) * de)
        print('Beta U = %.4f' % bu)
        x = ask('Nuevo D/E (vacio=no)', None, 'o')
        if x is not None:
            print('Nueva beta L = %.4f' % (bu * (1 + (1 - t) * x)))
    elif q == 4:
        w = ask('Pesos % (lista)', None, 'l'); r = ask('E[r] % (lista)', None, 'l')
        s = sum(w)
        Er = sum([w[j] * r[j] for j in range(len(w))]) / s
        print('E[r] cartera = %.4f%%' % Er)
        bs = ask('Betas (lista o 0)', 0, 'l')
        if len(bs) == len(w):
            print('Beta cartera = %.4f' % (sum([w[j] * bs[j] for j in range(len(w))]) / s))
        if len(w) == 2 and YN('Sigma de cartera (2 activos)?'):
            s1 = ask('sigma1 (%)'); s2 = ask('sigma2 (%)'); rho = ask('correlacion')
            a = w[0] / s; c = w[1] / s
            v = a * a * s1 * s1 + c * c * s2 * s2 + 2 * a * c * rho * s1 * s2
            print('sigma cartera = %.4f%%' % sqrt(v))
    elif q == 5:
        p = ask('Probabilidades % (lista)', None, 'l'); r = ask('Rentab. % (lista)', None, 'l')
        E = sum([p[j] * r[j] for j in range(len(p))]) / 100.0
        v = sum([p[j] * (r[j] - E) ** 2 for j in range(len(p))]) / 100.0
        print('E[r] = %.4f%%' % E)
        print('Varianza = %.4f (%%^2)' % v)
        print('sigma = %.4f%%' % sqrt(v))
        if YN('Historico (sin probs, n-1)?'):
            n = len(r); m = sum(r) / n
            v = sum([(x - m) ** 2 for x in r]) / (n - 1)
            print('media %.4f%% sigma %.4f%%' % (m, sqrt(v)))
    else:
        r = ask('E[r] (%)'); rf = ask('rf (%)'); s = ask('sigma (%) (0=no)', 0)
        b = ask('beta (0=no)', 0)
        if s:
            print('Sharpe = %.4f' % ((r - rf) / s))
        if b:
            print('Treynor = %.4f%%' % ((r - rf) / b))

# ---------------------------------------------------------------- 15 ayuda
def m_ayuda():
    print('Atajos al teclear datos:')
    print(' af(r,n) fvaf(r,n) df(r,n)')
    print(' ear(apr,m)  ^ potencia')
    print(' lista: -70 10.75x10')
    print(' s=salir  e=atras')

# ---------------------------------------------------------------- motor
def ejecutar(f):
    global PLAY, REC, OLD
    PLAY = None; EDIT[0] = -1; OLD = {}
    while True:
        REC = []; PI[0] = 0
        try:
            f()
        except Salir:
            print('<< menu'); return
        except Atras:
            if not REC:
                return
            PLAY = REC[:-1]; EDIT[0] = -1
            print('<< atras: repito y pido el ultimo dato')
            continue
        except Exception as ex:
            print('Error:', ex)
        print('--- FIN ---')
        print(' 1 menu  2 cambiar un dato  3 repetir')
        try:
            r = leer('Opcion [1]: ')
        except (Salir, Atras):
            return
        if r == '2':
            datos = REC
            j = 0
            for k, v in datos:
                j += 1
                print('%d %s = %s' % (j, k.replace('op:', '')[:20], v))
            try:
                n = int(leer('n del dato: '))
            except Exception:
                return
            if not 1 <= n <= len(datos):
                return
            PLAY = datos; EDIT[0] = n - 1
            OLD = {}
            for k, v in datos:
                OLD[k] = v
        elif r == '3':
            PLAY = None; EDIT[0] = -1; OLD = {}
        else:
            return

def main():
    global PLAY
    print('FACA - s salir, e atras')
    fs = [m_tvm, m_rentas, m_tipos, m_prestamo, m_fases, m_van, m_proyecto, m_breakeven,
          m_estados, m_ratios, m_impuestos, m_bonos, m_acciones, m_riesgo, m_ayuda]
    while True:
        PLAY = None
        print('========= FACA =========')
        try:
            m = opt('Menu', ['TVM 5 teclas', 'Rentas/perpetuidades', 'Tipos APR EAR real',
                             'Prestamos', 'Ahorro -> renta (2 fases)', 'VAN TIR payback PI',
                             'Proyecto FCF ano a ano', 'Break-even DOL E[NPV]', 'OCF NCS CFFA / balance',
                             'Ratios: reconstruir', 'Impuestos por tramos', 'Bonos', 'Acciones',
                             'CAPM WACC beta', 'Ayuda', 'Salir'])
        except Salir:
            return
        except Atras:
            continue
        if m == 16:
            return
        ejecutar(fs[m - 1])

main()
