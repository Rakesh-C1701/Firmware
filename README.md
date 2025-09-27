
Multimedia Subsystem Exploration - Example code
----------------------------------------------
Files:
- simulate_pipeline.py : Simulate a MediaCodec + SurfaceFlinger buffer flow and emit trace lines.
- parse_trace.py      : Parse the trace lines and produce a timeline image (timeline.png).
- sample_trace.log    : Example log generated from simulate_pipeline.py

Quick start:
$ python3 simulate_pipeline.py   # writes sample_trace.log
$ python3 parse_trace.py sample_trace.log  # writes timeline.png and summary.txt
