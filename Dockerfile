FROM python:3.12.4

# Set working directory
WORKDIR /app

# Copy your distribution tarball
COPY dist/ds_service-1.0.tar.gz .

# Install the distribution package
RUN pip install --no-cache-dir ds_service-1.0.tar.gz

# Expose the service port
EXPOSE 8010

# Start the FastAPI app with Uvicorn
# Assuming your entrypoint is app.main:app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8010"]
