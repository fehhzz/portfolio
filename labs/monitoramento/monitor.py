"""Laboratório local: correlaciona sinais de players a incidentes em SQLite."""
import argparse
import json
import sqlite3
from contextlib import closing
from dataclasses import dataclass
from datetime import datetime, timezone

SCHEMA = """
CREATE TABLE IF NOT EXISTS signals (
    device TEXT NOT NULL, observed_at TEXT NOT NULL, state TEXT NOT NULL,
    PRIMARY KEY (device, observed_at)
);
CREATE TABLE IF NOT EXISTS incidents (
    id INTEGER PRIMARY KEY, device TEXT NOT NULL, category TEXT NOT NULL,
    opened_at TEXT NOT NULL, last_seen_at TEXT NOT NULL, closed_at TEXT
);
CREATE UNIQUE INDEX IF NOT EXISTS one_open
    ON incidents(device) WHERE closed_at IS NULL;
"""


@dataclass(frozen=True)
class Signal:
    device: str
    observed_at: str
    reachable: bool
    playing: bool

    def normalized(self) -> tuple[str, str, str]:
        if not isinstance(self.device, str) or not self.device.strip():
            raise ValueError("identificador do ponto obrigatório")
        if type(self.reachable) is not bool or type(self.playing) is not bool:
            raise ValueError("reachable e playing devem ser booleanos")
        if self.playing and not self.reachable:
            raise ValueError("sinal contraditório: ponto inacessível e em reprodução")
        moment = datetime.fromisoformat(self.observed_at)
        if moment.utcoffset() is None:
            raise ValueError("horário sem fuso")
        stamp = moment.astimezone(timezone.utc).isoformat(timespec="microseconds")
        state = "offline" if not self.reachable else "reproducao" if not self.playing else "normal"
        return self.device.strip(), stamp, state


class Monitor:
    def __init__(self, db: sqlite3.Connection):
        self.db = db
        self.db.row_factory = sqlite3.Row
        self.db.executescript(SCHEMA)

    def apply(self, signal: Signal) -> str:
        device, stamp, state = signal.normalized()
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            seen = self.db.execute(
                "SELECT state FROM signals WHERE device=? AND observed_at=?", (device, stamp)
            ).fetchone()
            if seen:
                if seen["state"] != state:
                    raise ValueError("sinais conflitantes para o mesmo ponto e horário")
                return "duplicado"
            prior = self.db.execute(
                "SELECT * FROM signals WHERE device=? ORDER BY observed_at DESC LIMIT 1", (device,)
            ).fetchone()
            if prior and stamp < prior["observed_at"]:
                raise ValueError("sinal fora de ordem")
            self.db.execute("INSERT INTO signals VALUES (?, ?, ?)", (device, stamp, state))
            current = self.db.execute(
                "SELECT id FROM incidents WHERE device=? AND closed_at IS NULL", (device,)
            ).fetchone()
            if state == "normal":
                if current:
                    self.db.execute(
                        "UPDATE incidents SET closed_at=? WHERE id=?", (stamp, current["id"])
                    )
                    return "recuperado"
                return "normal"
            if current:
                self.db.execute(
                    "UPDATE incidents SET category=?, last_seen_at=? WHERE id=?",
                    (state, stamp, current["id"]),
                )
                return "atualizado"
            if prior and prior["state"] == state:
                self.db.execute(
                    "INSERT INTO incidents(device, category, opened_at, last_seen_at) VALUES (?, ?, ?, ?)",
                    (device, state, stamp, stamp),
                )
                return "aberto"
            return "observacao"

    def report(self) -> list[dict]:
        return [dict(row) for row in self.db.execute("SELECT * FROM incidents ORDER BY id")]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", required=True, help="banco SQLite dedicado ao laboratório")
    parser.add_argument("events", help="arquivo JSONL, em ordem por ponto")
    args = parser.parse_args()
    try:
        with closing(sqlite3.connect(args.db)) as db, open(args.events, encoding="utf-8") as source:
            monitor = Monitor(db)
            for number, line in enumerate(source, start=1):
                if not line.strip():
                    continue
                try:
                    monitor.apply(Signal(**json.loads(line)))
                except (ValueError, TypeError) as exc:
                    parser.error(f"linha {number}: {exc}")
            print(json.dumps(monitor.report(), ensure_ascii=False, indent=2))
    except (OSError, sqlite3.Error) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
