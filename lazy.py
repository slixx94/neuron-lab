"""lazy.py - load torch and transformers only when something really uses them.

Importing them takes seconds, but reports, "neuron_lab.py list" and jobs that are already complete never need them.
    torch = LazyModule("torch")      works like  import torch , but the import happens at the first  torch.something
    @inference_mode                  works like  @torch.inference_mode() , but without importing torch at that point
"""
import functools
import importlib


class LazyModule:
    def __init__(self, name):
        self.__dict__["_name"] = name

    def __getattr__(self, attribute):
        return getattr(importlib.import_module(self._name), attribute)


def inference_mode(function):
    @functools.wraps(function)
    def run(*args, **kwargs):
        with importlib.import_module("torch").inference_mode():
            return function(*args, **kwargs)
    return run
