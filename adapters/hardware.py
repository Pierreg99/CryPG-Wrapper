"""Conservative capability inventory. No device scans, no identifiers, no GPU claims."""
import os
import platform
import struct
import sys

def capabilities():
    count=os.cpu_count()
    return {"schema":1,"os":platform.system(),"architecture":platform.machine(),
            "pointer_bits":struct.calcsize("P")*8,"byte_order":sys.byteorder,
            "logical_cpus":count if isinstance(count,int) and count>0 else None,
            "gpu":{"status":"NOT_PROBED"},"native_plugin":{"status":"NOT_PROBED"}}
