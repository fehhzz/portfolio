"""Demonstração independente de indicadores para mídia digital (Python 3.10+)."""

import argparse
import json
from datetime import date, datetime
from typing import Sequence


def date_br(value: str) -> date:
    """Converte datas estritas dd/mm/aaaa, sem aceitar valores ambíguos."""
    parsed = datetime.strptime(value, "%d/%m/%Y").date()
    if parsed.strftime("%d/%m/%Y") != value:
        raise ValueError("use o formato dd/mm/aaaa")
    return parsed


def days_since(reference: date | None, today: date) -> int | None:
    if reference is None:
        return None
    if reference > today:
        raise ValueError("a data de referência não pode estar no futuro")
    return (today - reference).days


def countdown(target: datetime, now: datetime) -> dict[str, int]:
    """Retorna apenas dias, horas e minutos inteiros; para em zero no prazo."""
    if target.utcoffset() is None or now.utcoffset() is None:
        raise ValueError("informe o fuso horário nos dois horários")
    minutes = max(0, int((target - now).total_seconds())) // 60
    days, rest = divmod(minutes, 24 * 60)
    hours, minutes = divmod(rest, 60)
    return {"days": days, "hours": hours, "minutes": minutes}


def cli(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    since = subs.add_parser("dias", help="dias desde a última ocorrência")
    since.add_argument("--hoje", required=True, metavar="DD/MM/AAAA")
    since.add_argument("--producao", metavar="DD/MM/AAAA")
    since.add_argument("--distribuicao", metavar="DD/MM/AAAA")
    timer = subs.add_parser("contagem", help="tempo até a data-alvo")
    timer.add_argument("--agora", required=True, metavar="ISO8601")
    timer.add_argument("--alvo", required=True, metavar="ISO8601")
    args = parser.parse_args(argv)
    try:
        if args.command == "dias":
            today = date_br(args.hoje)
            data = {
                "producao": days_since(date_br(args.producao) if args.producao is not None else None, today),
                "distribuicao": days_since(date_br(args.distribuicao) if args.distribuicao is not None else None, today),
            }
        else:
            data = countdown(datetime.fromisoformat(args.alvo), datetime.fromisoformat(args.agora))
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(data, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(cli())
