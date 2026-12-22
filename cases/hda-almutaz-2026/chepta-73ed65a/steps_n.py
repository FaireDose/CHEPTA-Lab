"""Sensitivity (no verdict): theoretical stages of Lab's column, conventional plant, R 0.5, feed kept on stage 4."""
from model import with_column, by_spec, request
RUNS = [(f"n1{i}-conv-R0.5-N{n}", (lambda n=n: request(by_spec(with_column(0.5, stages=n)))), f"SENSITIVITY conventional, {n} stages, feed on 4")
        for i, n in enumerate([6, 8, 12, 15], 1)]
