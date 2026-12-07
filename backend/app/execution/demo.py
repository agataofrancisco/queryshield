"""Executor read-only sintético para o deploy gratuito.

Não liga a uma base externa nem executa SQL arbitrário. Recebe apenas SQL que já passou
no mesmo validador do QueryShield e devolve resultados determinísticos identificados como demo.
"""

from __future__ import annotations

from typing import Any

from backend.app.execution.executor import ExecutionResult


class DemoExecutor:
    is_demo = True

    def open(self) -> None:
        return None

    def close(self) -> None:
        return None

    def ping(self) -> bool:
        return True

    def execute(
        self, sql: str, parameters: dict[str, Any] | None, seller_id: int | None = None
    ) -> ExecutionResult:
        lowered = sql.lower()
        if "count(" in lowered:
            columns = ("count", "data_source")
            rows = [[1284, "synthetic_demo"]]
        elif "sum(" in lowered or "revenue" in lowered or "receita" in lowered:
            columns = ("revenue_aoa", "data_source")
            rows = [[18450000, "synthetic_demo"]]
        elif "group by" in lowered or "status" in lowered:
            columns = ("status", "orders", "data_source")
            rows = [
                ["delivered", 820, "synthetic_demo"],
                ["shipped", 214, "synthetic_demo"],
                ["pending", 96, "synthetic_demo"],
            ]
        else:
            columns = ("result", "data_source")
            rows = [["Consulta validada em modo demo", "synthetic_demo"]]
        return ExecutionResult(
            columns=columns,
            rows=rows,
            row_count=len(rows),
            truncated=False,
            elapsed_ms=1.0,
        )

    def explain(
        self, sql: str, parameters: dict[str, Any] | None, seller_id: int | None = None
    ) -> list[str]:
        return [
            "Demo plan: validated read-only query",
            "Data source: synthetic_demo",
            "No external database was contacted",
        ]
