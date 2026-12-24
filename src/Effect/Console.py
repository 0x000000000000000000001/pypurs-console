# pypurs: raw
import sys
import time as _time

_timers: dict[str, int] = {}


def log(s):
    def _eff():
        print(s, flush=True)

    return _eff


def warn(s):
    def _eff():
        print(s, file=sys.stderr, flush=True)

    return _eff


def error(s):
    def _eff():
        print(s, file=sys.stderr, flush=True)

    return _eff


def info(s):
    def _eff():
        print(s, flush=True)

    return _eff


def debug(s):
    def _eff():
        print(s, flush=True)

    return _eff


def time(s):
    def _eff():
        _timers[s] = _time.perf_counter_ns()

    return _eff


def timeLog(s):
    def _eff():
        start = _timers.get(s)
        if start is not None:
            ms = (_time.perf_counter_ns() - start) / 1_000_000.0
            print(f"{s}: {ms:.3f}ms", flush=True)

    return _eff


def timeEnd(s):
    def _eff():
        start = _timers.pop(s, None)
        if start is not None:
            ms = (_time.perf_counter_ns() - start) / 1_000_000.0
            print(f"{s}: {ms:.3f}ms", flush=True)

    return _eff


def clear():
    pass


def group(s):
    def _eff():
        print(s, flush=True)

    return _eff


def groupCollapsed(s):
    def _eff():
        print(s, flush=True)

    return _eff


def groupEnd():
    pass
