FROM eclipse-temurin:17-jre

ENV BASEX_VERSION=10.7

RUN apt-get update && apt-get install -y wget unzip && \
    wget https://files.basex.org/releases/${BASEX_VERSION}/basex-${BASEX_VERSION}.zip && \
    unzip basex-${BASEX_VERSION}.zip -d /opt && \
    mv /opt/basex-${BASEX_VERSION} /opt/basex && \
    rm basex-${BASEX_VERSION}.zip

WORKDIR /opt/basex

EXPOSE 8984 1984

CMD ["bin/basexhttp"]
