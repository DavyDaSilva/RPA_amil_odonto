import argparse
import json
import os
from datetime import date

from .facilite import ErroFacilite, consultar_apolices
from .models import Cliente
from .services import planejar


DEMO_CLIENTE = Cliente(
    "Cliente Demonstração",
    "00.000.000/0000-00",
    "1002",
    ("1001", "1002"),
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Prévia local do fluxo AMIL Odontológico.")
    parser.add_argument("--data", type=date.fromisoformat, metavar="AAAA-MM-DD")
    parser.add_argument("--ciclo", type=int, choices=(1, 15))
    parser.add_argument("--listar-facilite", action="store_true", help="Consulta as apólices ativas AMIL Odonto.")
    parser.add_argument("--cliente")
    parser.add_argument("--cnpj")
    parser.add_argument("--apolice-central")
    parser.add_argument("--contrato", action="append", help="Repita para cada contrato na ordem do portal.")
    args = parser.parse_args()
    cliente = DEMO_CLIENTE
    dados_cliente = (args.cliente, args.cnpj, args.apolice_central, args.contrato)
    if args.listar_facilite:
        if any(dados_cliente) or args.data or args.ciclo:
            parser.error("--listar-facilite é usado sem argumentos da prévia.")
        autorizacao = os.getenv("FACILITE_AUTHORIZATION")
        try:
            registros = consultar_apolices({"Authorization": autorizacao} if autorizacao else None)
        except ErroFacilite as erro:
            parser.exit(1, f"{erro}\n")
        resumo = [
            {"cliente": registro.cliente, "apolice": registro.apolice, "acesso_disponivel": registro.acesso is not None}
            for registro in registros
        ]
        print(json.dumps(resumo, ensure_ascii=True, indent=2))
        return 0
    if args.data is None or args.ciclo is None:
        parser.error("Informe --data e --ciclo para gerar uma prévia.")
    if any(dados_cliente):
        if not all(dados_cliente):
            parser.error("Informe --cliente, --cnpj, --apolice-central e --contrato juntos.")
        try:
            cliente = Cliente(args.cliente, args.cnpj, args.apolice_central, tuple(args.contrato))
        except ValueError as erro:
            parser.error(str(erro))
    plano = planejar(cliente, args.data, args.ciclo)
    print(json.dumps(plano, ensure_ascii=True, indent=2))
    return 0
