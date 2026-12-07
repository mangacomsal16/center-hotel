# -*- coding: utf-8 -*-
"""Gera a tabela editavel de tarifas e confere o modelo contra as tabelas impressas."""
import io, os, re

# ---------- valores lidos das fotos: coluna "1 diaria" (Planeta: "2 diarias") ----------
TAB = {
 "baixa": {
   "standard-cafe":   [155, 230, 345, 455, 560],
   "standard-pensao": [240, 400, 600, 795, 985],
   "superior-cafe":   [205, 280, 400, 510, 615],
   "superior-pensao": [290, 450, 650, 850, 1040],
 },
 "alta": {
   "standard-cafe":   [310, 365, 495, 615, 740],
   "standard-pensao": [395, 535, 750, 955, 1165],
   "superior-cafe":   [330, 420, 545, 670, 795],
   "superior-pensao": [450, 590, 800, 1010, 1220],
 },
 "reveillon": {
   "standard-cafe":   [805, 805, 1080, 1355, 1630],
   "standard-pensao": [1180, 1180, 1650, 2100, 2565],
   "superior-cafe":   [925, 925, 1200, 1475, 1750],
   "superior-pensao": [1300, 1300, 1760, 2225, 2685],
 },
 "carnaval": {
   "standard-cafe":   [410, 460, 615, 770, 930],
   "standard-pensao": [590, 665, 935, 1195, 1460],
   "superior-cafe":   [460, 525, 680, 835, 995],
   "superior-pensao": [640, 735, 995, 1260, 1530],
 },
 "planeta": {
   "standard-cafe":   [745, 875, 1175, 1475, 1775],
   "superior-cafe":   [790, 1010, 1310, 1610, 1910],
 },
}

# ---------- grades completas impressas, para conferencia (1..5 diarias) ----------
IMPRESSO = {
 ("baixa", "standard-cafe"): [
   [155,310,465,620,775],[230,460,690,920,1150],[345,690,1035,1380,1725],
   [455,910,1365,1820,2275],[560,1120,1680,2240,2800]],
 ("baixa", "standard-pensao"): [
   [240,480,720,960,1200],[400,800,1200,1600,2000],[600,1200,1800,2400,3000],
   [795,1590,2385,3180,3975],[985,1970,2955,3940,4925]],
 ("baixa", "superior-cafe"): [
   [205,410,615,820,1025],[280,560,840,1120,1400],[400,800,1200,1600,2000],
   [510,1020,1530,2040,2550],[615,1230,1845,2460,3075]],
 ("baixa", "superior-pensao"): [
   [290,580,870,1160,1450],[450,900,1350,1800,2250],[650,1300,1950,2600,3250],
   [850,1700,2550,3400,4250],[1040,2080,3120,4160,5200]],
 ("alta", "standard-cafe"): [
   [310,620,930,1240,1550],[365,730,1095,1460,1825],[495,990,1485,1980,2475],
   [615,1230,1845,2460,3075],[740,1480,2220,2960,3700]],
 ("alta", "standard-pensao"): [
   [395,790,1185,1580,1975],[535,1070,1605,2140,2675],[750,1500,2250,3000,3750],
   [955,1910,2865,3820,4775],[1165,2330,3495,4660,5825]],
 ("alta", "superior-cafe"): [
   [330,660,990,1320,1650],[420,840,1260,1680,2100],[545,1090,1635,2180,2725],
   [670,1340,2010,2680,3350],[795,1590,2385,3180,3975]],
 ("alta", "superior-pensao"): [
   [450,900,1350,1800,2250],[590,1180,1770,2360,2950],[800,1600,2400,3200,4000],
   [1010,2020,3030,4040,5050],[1220,2440,3660,4880,6100]],
 ("reveillon", "standard-cafe"): [
   [805,1170,1535,1900,2265],[805,1170,1535,1900,2265],[1080,1575,2070,2565,3060],
   [1355,1970,2585,3200,3815],[1630,2370,3110,3850,4590]],
 ("reveillon", "standard-pensao"): [
   [1180,1715,2250,2785,3320],[1180,1715,2250,2785,3320],[1650,2400,3150,3900,4650],
   [2100,3055,4010,4965,5920],[2565,3730,4895,6060,7225]],
 ("reveillon", "superior-cafe"): [
   [925,1345,1765,2185,2605],[925,1345,1765,2185,2605],[1200,1745,2290,2835,3380],
   [1475,2145,2815,3485,4155],[1750,2545,3340,4135,4930]],
 ("reveillon", "superior-pensao"): [
   [1300,1890,2480,3070,3660],[1300,1890,2480,3070,3660],[1760,2560,3360,4160,4960],
   [2225,3235,4245,5255,6265],[2685,3905,5125,6345,7565]],
 ("carnaval", "standard-cafe"): [
   [410,820,1230,1540,1850],[460,920,1380,1745,2110],[615,1230,1845,2340,2835],
   [770,1540,2310,2925,3540],[930,1860,2790,3530,4270]],
 ("carnaval", "standard-pensao"): [
   [590,1180,1770,2165,2560],[665,1330,1995,2530,3065],[935,1870,2805,3555,4305],
   [1195,2390,3585,4540,5495],[1460,2920,4380,5545,6710]],
 ("carnaval", "superior-cafe"): [
   [460,920,1380,1710,2040],[525,1050,1575,1995,2415],[680,1360,2040,2585,3130],
   [835,1670,2505,3175,3845],[995,1990,2985,3780,4575]],
 ("carnaval", "superior-pensao"): [
   [640,1280,1920,2370,2820],[735,1470,2205,2795,3385],[995,1990,2985,3785,4585],
   [1260,2520,3780,4790,5800],[1530,3060,4590,5810,7030]],
}

# noites que cada temporada cobra com tarifa propria; o resto e alta
PROPRIAS = {"baixa": 99, "alta": 99, "reveillon": 1, "carnaval": 3, "planeta": 2}

erros = []
for (temp, combo), grade in IMPRESSO.items():
    base = TAB[temp][combo]
    alta = TAB["alta"][combo]
    n_prop = PROPRIAS[temp]
    for p in range(5):
        # no reveillon a linha de 1 pessoa e igual a de 2: minimo de 2 pessoas
        pe = max(p, 1) if temp == "reveillon" else p
        for noites in range(1, 6):
            proprias = min(noites, n_prop)
            esperado = proprias * base[pe] + (noites - proprias) * alta[pe]
            if abs(esperado - grade[p][noites - 1]) > 0.01:
                erros.append("%s %s %dpes %dnoites: modelo %s x impresso %s"
                             % (temp, combo, p + 1, noites, esperado, grade[p][noites - 1]))

print("celulas conferidas:", sum(25 for _ in IMPRESSO))
print("divergencias:", erros if erros else "nenhuma")

# ---------- gera o HTML da tabela editavel ----------
NOMES = {"baixa": "Baixa temporada", "alta": "Alta temporada", "reveillon": "Réveillon",
         "carnaval": "Carnaval", "planeta": "Planeta (pacote de 2 diárias)"}
REG = {"cafe": "café da manhã", "pensao": "pensão completa"}

def brl(v):
    s = "%0.2f" % v
    inteiro, dec = s.split(".")
    saida, c = "", 0
    for ch in reversed(inteiro):
        if c and c % 3 == 0: saida = "." + saida
        saida = ch + saida; c += 1
    return saida + "," + dec

linhas = []
for temp in ["baixa", "alta", "reveillon", "carnaval", "planeta"]:
    combos = list(TAB[temp].keys())
    legenda = ("valor do pacote de 2 diárias" if temp == "planeta" else "valor de 1 diária")
    linhas.append('        <h4 style="margin:30px 0 10px">%s <span class="mini" style="font-weight:400">— %s</span></h4>'
                  % (NOMES[temp], legenda))
    linhas.append('        <table class="tabela-precos">')
    cab = "".join("<th>%s %s</th>" % (c.split("-")[0].capitalize(), REG[c.split("-")[1]]) for c in combos)
    linhas.append('          <thead><tr><th>Pessoas</th>%s</tr></thead>' % cab)
    linhas.append('          <tbody>')
    for p in range(1, 6):
        celulas = "".join('<td>R$ <span data-preco="%s-%d">%s</span></td>' % (
            temp + "-" + c, p, brl(TAB[temp][c][p - 1])) for c in combos)
        linhas.append('            <tr><td>%d %s</td>%s</tr>' % (p, "pessoa" if p == 1 else "pessoas", celulas))
    linhas.append('          </tbody>')
    linhas.append('        </table>')

bloco = "\n".join(linhas)
io.open(r"C:\Users\otavi\AppData\Local\Temp\claude\s\271356803892\scratchpad\tabela.html",
        "w", encoding="utf-8").write(bloco)
print("\ntabela.html gerada:", len(bloco), "bytes,", bloco.count("data-preco"), "valores")
