"""
TASK 29 - EASY: "Parallel Job Runner & Benchmark"
==================================================
Goal: Practise `concurrent.futures.ThreadPoolExecutor`, `submit()`,
      `as_completed()`, `future.result()`, error handling across threads,
      `time.perf_counter()` benchmarking, `datetime` UTC timestamps, and
      `logging`.

Input file (already provided in data/, do NOT modify it):
    data/jobs.csv   -> columns: job_id, task_name, duration_sec, should_fail

Output file (your program creates it inside output/):
    output/run_report.json

HOW THIS TASK IS ORGANISED
--------------------------
Build the program step by step in the order below.

PART 0 - Project setup & logging
--------------------------------
1. Define constants at the top of the file using pathlib:
       BASE_DIR    = Path(__file__).parent.resolve()
       DATA_DIR    = BASE_DIR / "data"
       OUTPUT_DIR  = BASE_DIR / "output"
       JOBS_FILE   = DATA_DIR / "jobs.csv"
       REPORT_FILE = OUTPUT_DIR / "run_report.json"

2. Configure `logging` (level=INFO) so every log line shows time, thread name,
   and message, for example:
       12:30:01 [ThreadPoolExecutor-0_1] Finished J02 (0.25s)

3. At the start of main():
   - Check that JOBS_FILE exists; if not, log/print an error and sys.exit(1).
   - Create OUTPUT_DIR if it does not exist yet.

PART 1 - Load jobs
------------------
4. Read data/jobs.csv with csv.DictReader (encoding="utf-8", newline="").
   - Strip spaces around values.
   - Convert `duration_sec` to float.
   - Convert `should_fail` to bool ("true" -> True, "false" -> False).
   - Return a list of job dictionaries.

PART 2 - Worker function
------------------------
5. Write `run_job(job: dict) -> dict` (or without type hints if you prefer):
   - Record `started_at = datetime.now(timezone.utc).isoformat()`.
   - Simulate I/O work with `time.sleep(job["duration_sec"])`.
   - If `job["should_fail"]` is True, raise `RuntimeError(f"Job {job['job_id']} failed during execution")`.
   - Record `finished_at = datetime.now(timezone.utc).isoformat()`.
   - Log completion and return a result dictionary:
         {
             "job_id": ...,
             "task_name": ...,
             "status": "ok",
             "duration_sec": ...,
             "started_at": ...,
             "finished_at": ...
         }

PART 3 - Sequential vs Parallel benchmark
-----------------------------------------
6. Write `run_sequential(jobs)`:
   - Measure total elapsed time using `time.perf_counter()`.
   - Run `run_job(job)` for every job one by one inside a `try/except RuntimeError`.
   - Return `(elapsed_sec, results)`.

7. Write `run_parallel(jobs, max_workers=4)`:
   - Measure total elapsed time using `time.perf_counter()`.
   - Use `with ThreadPoolExecutor(max_workers=max_workers) as executor:`.
   - Submit every job with `executor.submit(run_job, job)` and keep a mapping:
         futures = {executor.submit(run_job, job): job for job in jobs}
   - Iterate with `concurrent.futures.as_completed(futures)`:
       * Call `result = future.result()` inside `try / except Exception as err:`.
       * If it succeeds, append `result` to `results`.
       * If it raises, log the failure with `logging.error(...)` and append:
             {
                 "job_id": job["job_id"],
                 "task_name": job["task_name"],
                 "status": "failed",
                 "error": str(err)
             }
   - Return `(elapsed_sec, results)`.

PART 4 - Report & summary
-------------------------
8. Sort the parallel `results` list by `job_id` (ascending).
9. Calculate `speedup = round(seq_elapsed / par_elapsed, 2)`.
10. Write output/run_report.json (indented, encoding="utf-8", ensure_ascii=False):
        {
            "generated_at_utc": "...",
            "total_jobs": 12,
            "succeeded": 10,
            "failed": 2,
            "sequential_sec": ...,
            "parallel_sec": ...,
            "speedup": ...,
            "results": [...]
        }
11. Log/print a short summary comparing sequential vs parallel time and speedup.

CHECKLIST
---------
[ ] Uses `submit()` + `as_completed()` + `future.result()` (NOT silent `map()`)
[ ] Worker exceptions do NOT crash the whole program and are recorded as "failed"
[ ] Uses `time.perf_counter()` (NOT `time.time()`) for benchmarking
[ ] Uses `datetime.now(timezone.utc)` (aware UTC datetimes, NOT naive `now()`)
[ ] Parallel run is noticeably faster than sequential run (~3x-4x with 4 workers)
[ ] Paths work from any working directory via `Path(__file__).parent.resolve()`
[ ] Guarded with `if __name__ == "__main__":`

# ======== WRITE YOUR CODE BELOW ========
"""
