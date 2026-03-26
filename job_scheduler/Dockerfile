FROM python:3.12-slim
WORKDIR /workspace

COPY app/requirements.txt /tmp/app-requirements.txt

RUN pip install --no-cache-dir -r /tmp/app-requirements.txt

COPY app /workspace/app
COPY fake_services /workspace/fake_services
COPY job_scheduler /workspace/job_scheduler

ENV PYTHONPATH=/workspace:/workspace/app

CMD ["python", "-m", "job_scheduler.job_scheduler"]