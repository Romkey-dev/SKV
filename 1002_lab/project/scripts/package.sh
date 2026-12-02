#!/bin/sh
set -eu
mkdir -p dist
tar -czf "dist/task-api-$(cat VERSION)-${APP_ENV:-ci}.tar.gz" VERSION requirements.txt Dockerfile src/main.py
