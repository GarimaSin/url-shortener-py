import time, threading
class SnowflakeGenerator:
    def __init__(self, machine_id: int):
        self.machine_id = machine_id & 0x3FF
        self.sequence = 0
        self.last_ts = -1
        self.lock = threading.Lock()
    def _timestamp(self):
        return int(time.time() * 1000)
    def next_id(self) -> int:
        with self.lock:
            ts = self._timestamp()
            if ts == self.last_ts:
                self.sequence = (self.sequence + 1) & 0xFFF
                if self.sequence == 0:
                    while ts <= self.last_ts:
                        ts = self._timestamp()
            else:
                self.sequence = 0
            self.last_ts = ts
            id_val = ((ts & 0x1FFFFFFFFFF) << 22) | (self.machine_id << 12) | self.sequence
            return id_val
