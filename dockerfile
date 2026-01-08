FROM python:3.13
WORKDIR /STRUCTURE_ENQUIRY
COPY . .
RUN pip install --no-cache-dir pytest
RUN pytest -v
ENTRYPOINT ["python", "employee.py"]