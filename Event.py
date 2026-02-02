events = {}

class Event:

    def __init__(self, name):
        self.name = name
        self.callbacks = []

    def add_callbacks(self, new_callback):
        self.callbacks.append(new_callback)

    def emit(self, *args, **kwargs):
        for cb in self.callbacks:
            cb(*args, **kwargs)


def register_event(name):
    events[name] = Event(name)

def on_event(name, cb):
    events[name].add_callbacks(cb)

def emit_event(name, *args, **kwargs):
    events[name].emit(*args, **kwargs)


# All games events
register_event("onPlayerColision")
register_event("onKeyDown")