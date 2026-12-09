"""Spec da NF-RM 5123 (PRT_5037, cobertura do depósito de lubrificantes), 03/12/2026 (João). Gera spec5123.json."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
PQ = json.load(open(r"C:\Users\GSV\Desktop\Trabalho\_sistema\_codex\1911_extracao\pq_contrato.json", encoding="utf-8"))
PT = json.load(open(os.path.join(AQUI, "peso_teorico.json"), encoding="utf-8"))["linhas"]

ITEM = "2.3.2"
prod = dict(ref="I1", item=ITEM, desc=PQ[ITEM]["desc"], ncm="73089010", un="t", preco=PQ[ITEM]["preco"],
            obs="Romaneio 5123: estrutura da cobertura do depósito de lubrificantes (pés de apoio, tesouras e suportes em "
                "W200x26,0 com chapas soldadas), des. B240-13-21562/21563/21564. Peso TEÓRICO da lista de material dos "
                "desenhos (aba Memória de Peso). PRT-5037 R.1 aprovada em 01/12/2026: 2.3.2 = 3,2 t (cabe). A LF-5037 só tem "
                "aterramento: nada desta NF é 6.1.")


def lin(i, desc, qtd, obs=""):
    return dict(item_rom=str(i), item_rom_pq=ITEM, desc=desc, qtd=qtd, un="PÇ", peso=PT[str(i)], ref="I1", obs=obs)


linhas = [
    lin(1, "PÉ DE APOIO (PEÇAS 02 E 04) - PERFIL W200X26,0 KG/M COM CHAPA DE BASE - 4310 MM - DES. B240-13-21562", 2,
        "A01–A04 do 21562"),
    lin(2, "TESOURA LADO ESQUERDO (PEÇA 01) - PERFIL W200X26,0 KG/M COM SUPORTES DAS TERÇAS - 5900 MM - DES. B240-13-21562", 1,
        "A09–A13 + A05–A07 (sup. calha) e A14–A15 (lig. platibanda) do 21562"),
    lin(3, "SUPORTE DA TESOURA (PEÇA 03) - PERFIL W200X26,0 KG/M - 1367 MM - DES. B240-13-21562", 1, "A16–A21 do 21562"),
    lin(4, "TESOURA CENTRAL (PEÇA 02) - PERFIL W200X26,0 KG/M COM SUPORTES DAS TERÇAS - 5900 MM - DES. B240-13-21563", 1,
        "A09–A13 do 21563"),
    lin(5, "SUPORTE DA TESOURA (PEÇA 08) - PERFIL W200X26,0 KG/M - 1367 MM - DES. B240-13-21563", 1, "A16–A21 do 21563"),
    lin(6, "TESOURA CENTRAL (PEÇA 02) - PERFIL W200X26,0 KG/M COM SUPORTES DAS TERÇAS - 5900 MM - DES. B240-13-21564", 1,
        "A09–A13 do 21564"),
    lin(7, "SUPORTE DA TESOURA (PEÇA 08) - PERFIL W200X26,0 KG/M - 1367 MM - DES. B240-13-21564", 1,
        "A16–A22 do 21564 (A21 = 4 pç pelo peso da lista)"),
]
tot = round(sum(l["peso"] for l in linhas), 2)

S = dict(
    romaneio="5123", romaneio_txt="2026-5123", prt_txt="PRT_5037 - FORNECIMENTO E MONTAGEM DE COBERTURA METALICA",
    data_rom="emissão 03/12/2026",
    produtos=[prod],
    linhas_rom=linhas,
    fat_notas=["Material fabricado pela GSV → NF de venda de produção (CFOP 5101, CST 000): todo material que passa por "
               "fabricação da GSV sai em NF de venda (Maraísa 23/11).",
               "Preço un. de venda = preço da PQ contratual (R$/t, já com impostos). Valor da linha = ROUND(Qtde × preço, 2), como na NF.",
               "Qtde = peso TEÓRICO ÷ 1000, com 4 casas (o Omie emite a quantidade com 4 casas). Decisão do João (03/12): com todas as "
               "dimensões no desenho, vale o peso teórico (aba Memória de Peso).",
               f"Romaneio 2026-5123 (7 itens): {tot:.2f} kg teóricos (perfis W200x26,0 884,36 kg + chapas/tubo/cantoneira) → "
               "item 2.3.2 (R$ 35.422,20/t). O romaneio do Mateus dizia 1.090 kg; o João corrigiu para 1.110 kg; teórico "
               f"{tot:.2f} kg."],
    rom_notas=["Peso por linha = peso teórico da lista de material dos desenhos B240-13-21562/21563/21564 r0 (aço 7.850 kg/m³; "
               "W200x26,0 = 26,0 kg/m, como na lista). Parafusos, porcas e arruelas (P01–P06) fora: não estão no romaneio.",
               "O romaneio cita REV. 1 dos desenhos; no Drive (SGQ\\07. PROJETOS\\PRT_5037) só há a r0.",
               "Desenho 21564, posição A21 (chapa 190 x 64 x 3/8\"): a lista diz 12 pç, mas o peso total (3,60 kg) é de 4 pç, como "
               "nos desenhos 21562/21563. Considerado 4 pç; se forem 12, +7,27 kg."],
)
json.dump(S, open(os.path.join(AQUI, "spec5123.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", tot, PQ[ITEM]["preco"], PQ[ITEM]["desc"][:80])
