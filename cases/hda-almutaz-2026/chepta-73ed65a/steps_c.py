"""Conventional plant with Lab's stabiliser column: the predeclared reflux scan."""
from model import with_column, request
RUNS = [(f"s0{i}-conv-R{r}", (lambda r=r: request(with_column(r))), f"with Lab's column, conventional, reflux ratio {r}, 10 stages, feed on 4")
        for i, r in enumerate([0.5, 1, 2, 5], 1)]
from model import by_spec
RUNS += [("s05-conv-R0.5-spec", lambda: request(by_spec(with_column(0.5))), "with Lab's column, conventional, R 0.5; 38 C by a flowsheet design specification on the distillate flow (solver route)"),
         ("s06-conv-R1-spec", lambda: request(by_spec(with_column(1))), "CHECK of the solver route: R 1 by the same route as s05, to compare with s02")]
