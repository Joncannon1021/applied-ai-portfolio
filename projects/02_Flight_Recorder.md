# Flight Recorder | Runtime observability and reproducibility
**Status:** implemented prototype; isolated wrapper/serialization self-test independently rerun successfully. Installation and live operation not verified.

## Purpose and architecture
Instrument existing API and decision functions → capture inputs, outputs, elapsed time and errors → serialize timestamped, sequenced records → compressed JSONL files. A read-only SQLite query captures selected position state. Source hashes support version identification. Installer includes backup, source checks and restoration path; it was not executed during portfolio preparation.

**Stack:** Python standard library, functools, gzip, JSON, hashlib, SQLite, pathlib, monotonic clock. Wraps existing MooMoo data calls; no additional market requests intended.

## Testing and limitations
The isolated test confirms that a wrapped synthetic function preserves its return value and writes readable compressed records. It does not prove full runtime transparency, deterministic replay, live integration or negligible latency. The recorder may capture sensitive raw inputs and state; original records must remain private. Redaction, retention limits and overhead measurement are future requirements.

## Contribution
Jonathan identified the need to explain live-versus-historical disagreement, authorized a diagnostic recorder and required unchanged strategy rules. AI-assisted implementation. Next: verify runtime capture, then build an independent exact-input replay harness.

## Public example
The included synthetic observability demo illustrates the general concept only; it is not extracted production code.
