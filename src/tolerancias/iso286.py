# -*- coding: utf-8 -*-
# Dados do sistema ISO 286-1 (tolerâncias-padrão IT e afastamentos fundamentais), nominal até 500 mm. Valores em µm.
MAIN = [3, 6, 10, 18, 30, 50, 80, 120, 180, 250, 315, 400, 500]
SUB = [3, 6, 10, 14, 18, 24, 30, 40, 50, 65, 80, 100, 120, 140, 160, 180, 200, 225, 250, 280, 315, 355, 400, 450, 500]
IT = {
 3: [2, 2.5, 2.5, 3, 4, 4, 5, 6, 8, 10, 12, 13, 15],
 4: [3, 4, 4, 5, 6, 7, 8, 10, 12, 14, 16, 18, 20],
 5: [4, 5, 6, 8, 9, 11, 13, 15, 18, 20, 23, 25, 27],
 6: [6, 8, 9, 11, 13, 16, 19, 22, 25, 29, 32, 36, 40],
 7: [10, 12, 15, 18, 21, 25, 30, 35, 40, 46, 52, 57, 63],
 8: [14, 18, 22, 27, 33, 39, 46, 54, 63, 72, 81, 89, 97],
 9: [25, 30, 36, 43, 52, 62, 74, 87, 100, 115, 130, 140, 155],
 10: [40, 48, 58, 70, 84, 100, 120, 140, 160, 185, 210, 230, 250],
 11: [60, 75, 90, 110, 130, 160, 190, 220, 250, 290, 320, 360, 400],
 12: [100, 120, 150, 180, 210, 250, 300, 350, 400, 460, 520, 570, 630],
 13: [140, 180, 220, 270, 330, 390, 460, 540, 630, 720, 810, 890, 970],
}
# afastamento superior es (eixos a-h) e inferior ei (j-zc). Listas por faixa MAIN, ou dicionário por faixa SUB.
ES = {
 'c': dict(zip(SUB, [-60, -70, -80, -95, -95, -110, -110, -120, -130, -140, -150, -170, -180, -200, -210, -230, -240, -260, -280, -300, -330, -360, -400, -440, -480])),
 'd': [-20, -30, -40, -50, -65, -80, -100, -120, -145, -170, -190, -210, -230],
 'e': [-14, -20, -25, -32, -40, -50, -60, -72, -85, -100, -110, -125, -135],
 'f': [-6, -10, -13, -16, -20, -25, -30, -36, -43, -50, -56, -62, -68],
 'g': [-2, -4, -5, -6, -7, -9, -10, -12, -14, -15, -17, -18, -20],
 'h': [0] * 13,
}
EI = {
 'k': [0, 1, 1, 1, 2, 2, 2, 3, 3, 4, 4, 4, 5],          # IT4 a IT7; fora disso, 0
 'm': [2, 4, 6, 7, 8, 9, 11, 13, 15, 17, 20, 21, 23],
 'n': [4, 8, 10, 12, 15, 17, 20, 23, 27, 31, 34, 37, 40],
 'p': [6, 12, 15, 18, 22, 26, 32, 37, 43, 50, 56, 62, 68],
 'r': dict(zip(SUB, [10, 15, 19, 23, 23, 28, 28, 34, 34, 41, 43, 51, 54, 63, 65, 68, 77, 80, 84, 94, 98, 108, 114, 126, 132])),
 's': dict(zip(SUB, [14, 19, 23, 28, 28, 35, 35, 43, 43, 53, 59, 71, 79, 92, 100, 108, 122, 130, 140, 158, 170, 190, 208, 232, 252])),
}
GRAUS_EIXO = {'c': [9, 10, 11], 'd': [8, 9, 10, 11], 'e': [7, 8, 9], 'f': [6, 7, 8], 'g': [5, 6, 7], 'h': [5, 6, 7, 8, 9, 10, 11, 12, 13],
              'js': [5, 6, 7, 8, 9, 10, 11], 'k': [5, 6, 7], 'm': [5, 6, 7], 'n': [5, 6, 7], 'p': [5, 6, 7], 'r': [5, 6, 7], 's': [5, 6, 7]}
GRAUS_FURO = {'C': [9, 10, 11], 'D': [8, 9, 10, 11], 'E': [7, 8, 9], 'F': [6, 7, 8], 'G': [6, 7], 'H': [6, 7, 8, 9, 10, 11, 12, 13],
              'JS': [6, 7, 8, 9, 10, 11], 'K': [6, 7, 8], 'M': [6, 7, 8], 'N': [6, 7, 8], 'P': [6, 7, 8, 9], 'R': [6, 7, 8], 'S': [6, 7, 8]}

def idx(d, lim):
    if not (0 < d <= 500): raise ValueError('fora de 0–500 mm')
    for i, b in enumerate(lim):
        if d <= b: return i

def val(t, d):
    return t[SUB[idx(d, SUB)]] if isinstance(t, dict) else t[idx(d, MAIN)]

def it(n, d): return IT[n][idx(d, MAIN)]

def eixo(letra, n, d):
    T = it(n, d)
    if letra == 'js': return T / 2, -T / 2
    if letra in ES:
        es = val(ES[letra], d); return es, es - T
    ei = val(EI[letra], d)
    if letra == 'k' and not (4 <= n <= 7): ei = 0
    return ei + T, ei

def furo(L, n, d):
    T = it(n, d); l = L.lower()
    if L == 'JS': return T / 2, -T / 2
    if l in ES:
        EI_ = -val(ES[l], d); return EI_ + T, EI_
    ei = val(EI[l], d)
    if l == 'k': ei = val(EI['k'], d)          # o K usa o ei do k de IT4–IT7
    delta = (T - it(n - 1, d)) if d > 3 else 0
    if (l in 'kmn' and n <= 8) or (l in 'prs' and n <= 7):
        ES_ = -ei + delta
        if l == 'm' and n == 6 and 250 < d <= 315: ES_ = -9   # caso especial da norma (em vez de −11)
    else:
        ES_ = -ei if l != 'k' else 0
    return ES_, ES_ - T

def ajuste(d, F, nf, e, ne):
    ESf, EIf = furo(F, nf, d); es, ei = eixo(e, ne, d)
    fmax, fmin = ESf - ei, EIf - es
    tipo = 'folga' if fmin >= 0 else ('interferência' if fmax <= 0 else 'incerto')
    return dict(furo=(ESf, EIf), eixo=(es, ei), fmax=fmax, fmin=fmin, tipo=tipo)
