"""Tira do gráfico 3D a pizza de linguagens.

Com o token padrão do Actions, os repositórios privados não entram na conta e a
pizza aparece vazia ("other"). O gráfico da pizza é o único grupo de primeiro
nível posicionado em x = 40 (ver create-svg.ts do github-profile-3d-contrib).
"""
import sys
import xml.etree.ElementTree as ET

NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)

caminho = sys.argv[1]
arvore = ET.parse(caminho)
raiz = arvore.getroot()
removidos = 0
for g in list(raiz.findall(f"{{{NS}}}g")):
    if g.get("transform", "").replace(" ", "").startswith("translate(40,"):
        raiz.remove(g)
        removidos += 1
arvore.write(caminho, encoding="unicode", xml_declaration=False)
print(f"grupos removidos: {removidos}")
