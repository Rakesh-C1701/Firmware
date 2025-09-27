
#!/usr/bin/env python3
"""Simulate a simplified Android multimedia pipeline:
App -> MediaCodec -> HAL/Driver -> SurfaceFlinger
Emits a timestamped trace log that parse_trace.py can consume.
"""
import time, random, sys
from datetime import datetime, timedelta

OUT="sample_trace.log"
stages = ["APP_SUBMIT", "MEDIACODEC_ENQUEUE", "HAL_PROCESS", "DRIVER_COMPLETE", "SURFACEFLINGER_COMPOSE", "FRAME_PRESENTED"]

def now(ts):
    return ts.strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]

def simulate(num_frames=50, out=OUT):
    ts = datetime.now()
    lines=[]
    for fid in range(1, num_frames+1):
        # app submit
        lines.append(f"{now(ts)} FRAME {fid} APP_SUBMIT\n")
        ts += timedelta(milliseconds=random.randint(2,8))
        # media codec enqueue
        lines.append(f"{now(ts)} FRAME {fid} MEDIACODEC_ENQUEUE queue_delay={random.randint(0,3)}\n")
        ts += timedelta(milliseconds=random.randint(1,10))
        # HAL processing (maybe occasional long tail)
        hal = random.randint(2,25)  # simulate occasional long HAL processing
        lines.append(f"{now(ts)} FRAME {fid} HAL_PROCESS duration={hal}\n")
        ts += timedelta(milliseconds=hal)
        # driver complete
        lines.append(f"{now(ts)} FRAME {fid} DRIVER_COMPLETE\n")
        ts += timedelta(milliseconds=random.randint(1,5))
        # surfaceflinger compose
        lines.append(f"{now(ts)} FRAME {fid} SURFACEFLINGER_COMPOSE\n")
        ts += timedelta(milliseconds=random.randint(1,6))
        # presented
        lines.append(f"{now(ts)} FRAME {fid} FRAME_PRESENTED\n")
        ts += timedelta(milliseconds=random.randint(8,16))
    with open(out, "w") as f:
        f.writelines(lines)
    print(f"Wrote {out} with {num_frames} frames")

if __name__ == '__main__':
    n = 50
    if len(sys.argv) > 1:
        try:
            n = int(sys.argv[1])
        except:
            pass
    simulate(num_frames=n)
