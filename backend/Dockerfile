FROM python:3.11

ENV SSL_CERT_DIR=/etc/ssl/certs
ENV LD_LIBRARY_PATH=/usr/local/lib:$LD_LIBRARY_PATH

WORKDIR /app

COPY backend .
# COPY . .

RUN apt-get update && \
    apt-get install --no-install-recommends -y \
    build-essential gcc curl libssl-dev ca-certificates libasound2 wget \
    libgl1-mesa-dev ffmpeg frei0r-plugins python3-dev default-libmysqlclient-dev \
    && apt-get -y clean \
    && rm -rf /var/lib/apt/lists/*


# OpenSSL installation
RUN wget -O - https://www.openssl.org/source/openssl-1.1.1u.tar.gz | tar zxf - && \
    cd openssl-1.1.1u && \
    ./config --prefix=/usr/local && \
    make -j $(nproc) && \
    make install_sw install_ssldirs && \
    ldconfig -v

RUN python3 -m pip install --upgrade pip
RUN python3 -m pip install --no-cache-dir -r requirements.txt

EXPOSE 8765

CMD ["python3", "backend.py"]
