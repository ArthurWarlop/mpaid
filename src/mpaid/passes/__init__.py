"""Detection passes: one module per technique, each implementing :class:`Pass`."""

from mpaid.passes.base import Family, Input, Pass, PassMeta, PassResult

__all__ = ["Family", "Input", "Pass", "PassMeta", "PassResult"]
