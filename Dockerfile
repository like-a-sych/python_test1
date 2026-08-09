FROM ubuntu:latest
LABEL authors="sych"

ENTRYPOINT ["top", "-b"]