import concurrent.futures
import csv
import datetime
import json
import logging
import sys
import time
from pathlib import Path

BASE_DIR = Path(__file__).parent.resolve()
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
JOBS_FILE = DATA_DIR / "jobs.csv"
REPORT_FILE = OUTPUT_DIR / "run_report.json"
logging.basicConfig(
    format="%(asctime)s [%(threadName)s] %(message)s",
    level=logging.INFO,
    datefmt="%H:%M:%S",
)


def main():
    if not JOBS_FILE.exists():
        logging.error("Jobs.csv doesn't exists")
        sys.exit(1)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    jobs = load_jobs()
    seq_elapsed, seq_results = run_sequential(jobs)
    par_elapsed, par_results = run_parallel(jobs)
    write_report(seq_elapsed, seq_results, par_elapsed, par_results)
    print(
        f"Sequential time: {round(seq_elapsed, 2)}, Parallel time: {round(par_elapsed, 2)}, Speedup: {round(seq_elapsed / par_elapsed, 2)}")


def load_jobs():
    with open(JOBS_FILE, "r", encoding="utf-8", newline="") as file:
        jobs = csv.DictReader(file)
        jobs_dic = list()
        for row in jobs:
            for key in row:
                row[key] = row[key].strip()
            row["duration_sec"] = float(row["duration_sec"])
            if row["should_fail"] == "true":
                row["should_fail"] = True
            else:
                row["should_fail"] = False
            jobs_dic.append(row)
        return jobs_dic


def run_job(job):
    started_at = datetime.datetime.now(datetime.timezone.utc).isoformat()
    time.sleep(job["duration_sec"])
    if job["should_fail"]:
        logging.warning(f"{job["job_id"]} failed. Duration: {job["duration_sec"]}")
        raise RuntimeError(f"Job {job['job_id']} failed during execution")
    finished_at = datetime.datetime.now(datetime.timezone.utc).isoformat()
    logging.info(f"{job["job_id"]} Successfully done. Duration: {job["duration_sec"]}")
    response = {"job_id": job["job_id"],
                "task_name": job["task_name"],
                "status": "ok",
                "duration_sec": job["duration_sec"],
                "started_at": started_at,
                "finished_at": finished_at}
    return response


def run_sequential(jobs):
    start = time.perf_counter()
    results = list()

    for job in jobs:
        try:
            results.append(run_job(job))
        except RuntimeError as e:
            logging.error("%s failed: %s", job["job_id"], e)
            results.append({
                "job_id": job["job_id"],
                "task_name": job["task_name"],
                "status": "failed",
                "error": str(e),
            })
    elapsed = time.perf_counter() - start
    return elapsed, results


def run_parallel(jobs, max_workers=20):
    start = time.perf_counter()
    results = []
    futures = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        for job in jobs:
            future = executor.submit(run_job, job)
            futures[future] = job

        for future in concurrent.futures.as_completed(futures):
            job = futures[future]
            try:
                data = future.result()
                results.append(data)
            except Exception as err:
                logging.error("%s job failed: %s", job["job_id"], err)
                results.append({
                    "job_id": job["job_id"],
                    "task_name": job["task_name"],
                    "status": "error",
                    "reason": str(err),
                })
    elapsed = time.perf_counter() - start
    return elapsed, results


def write_report(seq_elapsed, seq_results, par_elapsed, par_results):
    succeeded = 0
    failed = 0
    tmp: Path = REPORT_FILE.with_name(REPORT_FILE.name + ".tmp")

    for row in seq_results:
        if row["status"] == "ok":
            succeeded += 1
        else:
            failed += 1
    summary = {"generated_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
               "total_jobs": len(seq_results),
               "succeeded": succeeded,
               "failed": failed,
               "sequential_sec": round(seq_elapsed, 2),
               "parallel_sec": round(par_elapsed, 2),
               "speedup": round(seq_elapsed / par_elapsed, 2),
               "sequential_results": sorted(seq_results, key=lambda item: item["job_id"]),
               "parallel_results": sorted(par_results, key=lambda item: item["job_id"])
               }
    try:
        with open(tmp, "w", encoding="utf-8") as file:
            json.dump(summary, file, indent=4, ensure_ascii=False)
        tmp.replace(REPORT_FILE)
    except (OSError, ValueError, TypeError):
        tmp.unlink(missing_ok=True)
        raise


if __name__ == "__main__":
    main()
