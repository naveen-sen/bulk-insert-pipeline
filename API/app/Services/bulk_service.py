from fastapi import BackgroundTasks, UploadFile
import uuid
import csv
import io
from pymongo.mongo_client import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client.batch_db
collection_name = db['batch_collection']

jobs = {}

def bulk_import_service(file: UploadFile, background_task: BackgroundTasks):
    job_id = str(uuid.uuid4())

    jobs[job_id] = {
        'status': 'processing',
        'processed': 0,
        'success': 0,
        'failed': 0
    }

    background_task.add_task(process_csv, file, job_id)

    return {"job_id": job_id} 


def process_csv(file: UploadFile, job_id: str):
    file.file.seek(0)

    text_file = io.TextIOWrapper(file.file, encoding='latin-1')
    reader = csv.DictReader(text_file)

    batch = []
    batch_size = 1000

    for row in reader:
        batch.append(row)

        if len(batch) == batch_size:
            insert_batch(batch, job_id)
            batch = []

    if batch:
        insert_batch(batch, job_id)

    jobs[job_id]['status'] = 'completed'
    text_file.close()


def insert_batch(batch, job_id):
    try:
        result = collection_name.insert_many(batch, ordered=False)
        inserted = len(result.inserted_ids)

        jobs[job_id]['success'] += inserted
        jobs[job_id]['failed'] += (len(batch) - inserted)

    except Exception as e:
        jobs[job_id]['failed'] += len(batch)

    jobs[job_id]['processed'] += len(batch)


def get_job_status_service(job_id):
    return jobs.get(job_id, {'error': 'invalid job id'})