"""Follower counts of the WhatsApp channel "Exército do Lula", transcribed from the facts researcher's notes
(fatos_linha_do_tempo_canal.md, table "Seguidores ao longo do tempo") and from estudos_janones_2026.md (TSE technical
information via Pessini Sobreira; press counts compiled by LABHDUFBA). Different sources, no common method; where a
source says "mais de X" the value is X. Usage: python -I 08_follower_series.py <out_csv>
"""
import sys, csv
ROWS = [
    ("2026-10-05", 0.055, "TSE Informação Técnica 001/2026 via Pessini Sobreira (manhã de 05/10)"),
    ("2026-10-06", 1.0, "idem (0,5 mi às 7h19, 1 mi às 15h55 de 06/10)"),
    ("2026-10-07", 1.5, "idem (meia-noite de 07/10)"),
    ("2026-10-11", 3.3, "idem; DJ 11/10: 'mais de 3 milhões'"),
    ("2026-10-13", 4.0, "DJ 13/10: 'mais de 4 milhões'"),
    ("2026-10-15", 4.3, "Folha via DJ, 14 a 15/10"),
    ("2026-10-17", 5.0, "LABHDUFBA (imprensa); Folha Painel 'superou 4 milhões'"),
    ("2026-10-20", 5.5, "petição de Flávio, DJ 21/10: 'mais de 5,5 milhões'"),
    ("2026-10-21", 7.0, "LABHDUFBA (imprensa)"),
    ("2026-10-23", 10.0, "DJ 23/10 'quase 10 milhões'; LABHDUFBA 10 mi"),
    ("2026-10-25", 10.8, "Folha/Época Negócios via DJ 25/10"),
]
with open(sys.argv[1], "w", newline="") as f:
    w = csv.writer(f); w.writerow(["data", "seguidores_mi", "fonte"]); w.writerows(ROWS)
print(len(ROWS), "rows")
