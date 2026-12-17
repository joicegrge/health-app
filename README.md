# Health-App

A small Flask app used to practise Docker and CI/CD. Practice code only. No company code or passwords.

Repository: https://github.com/joicegrge/health-app

## Contents
1. [The app](#the-app)
2. [Tests](#tests)
3. [Docker](#docker)
4. [CI pipeline](#ci-pipeline)
5. [Screenshots](#screenshots)
6. [Research answers](#research-answers)

## The app

### Endpoints
- `GET /health` returns `{"status": "ok"}`
- `POST /add` with JSON `{"a": 2, "b": 3}` returns `{"result": 5}`. If a or b is not a number it returns 400.

### Run locally
    py -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    py app.py

Open http://localhost:5000/health

## Tests
    pytest -v

There are 3 tests: health check, valid add, and a negative test (text instead of a number returns 400).

## Docker
    docker build -t health-app .
    docker run -d -p 8080:5000 --name health-app health-app

Open http://localhost:8080/health (host port 8080 maps to container port 5000).
Stop it with `docker rm -f health-app`.

## CI pipeline
The workflow is `.github/workflows/ci.yml`. On every push it runs two jobs:
1. `test` installs the requirements and runs `pytest`.
2. `build` builds the Docker image. It has `needs: test`, so it only runs if the tests pass.

To prove this, a test was broken on purpose and pushed. The `test` job failed and the `build` job was skipped, so no image was built. After the test was fixed, both jobs passed.

## Screenshots

**Tests pass locally (3 passed)**

![pytest 3 passed](screenshots/05-tests-3-passed.jpg)

**Test names, including the negative test**

![pytest verbose](screenshots/06-tests-verbose-with-negative-test.jpg)

**App running in a container**

![container running](screenshots/01-container-running.png)

![health endpoint](screenshots/07-health-endpoint-browser.jpg)

**Passed pipeline**

![pipeline passed](screenshots/02-pipeline-passed.png)

**Failed pipeline: test failed, build skipped (no image built)**

![pipeline failed](screenshots/03-pipeline-failed-build-skipped.png)

**All runs: passed, failed on purpose, then fixed**

![all runs](screenshots/04-pipeline-fixed-all-runs.png)

## Research answers

### 1. What problem does Docker solve?
Docker removes the "it works on my machine" problem. An app depends on a specific language version, libraries and settings, and these differ between a laptop, a tester's machine and a server. Docker packages the app with everything it needs into one unit that runs the same way on any machine with Docker. Benefits: consistency across dev, test and production; fast setup for new teammates; isolation between apps that need different versions; and easy automation in CI.

### 2. Image vs container vs virtual machine
- **Image:** a read-only template with the app, its dependencies and start instructions, built from a Dockerfile. Like a recipe or a class.
- **Container:** a running instance of an image. Many containers can run from one image. Like the dish made from the recipe, or an object.
- **Virtual machine (VM):** a full simulated computer with its own complete operating system on top of a hypervisor.

| | Container | Virtual machine |
|---|---|---|
| Includes | App and dependencies | Full guest OS and app |
| Kernel | Shares the host kernel | Has its own kernel |
| Size | Megabytes | Gigabytes |
| Startup | Seconds or less | Minutes |
| Isolation | Process level | Hardware level (stronger) |

### 3. Dockerfile, volume, port mapping
- **Dockerfile:** a text file of step-by-step instructions to build an image (`FROM`, `WORKDIR`, `COPY`, `RUN`, `EXPOSE`, `CMD`). This project's Dockerfile starts from `python:3.12-slim`, installs the requirements and runs `python app.py`.
- **Volume:** storage managed by Docker that lives outside the container, so data survives when the container is deleted. Used for databases, uploads and logs. Example: `docker run -v mydata:/app/data myapp`.
- **Port mapping:** a container has its own network, so its ports are not reachable by default. `-p host:container` connects a port on your computer to one inside the container. This project uses `-p 8080:5000`: localhost:8080 reaches port 5000 in the container.

### 4. Integration vs delivery vs deployment
- **Continuous Integration (CI):** developers merge code often, and every push automatically builds and tests it, so problems are found within minutes.
- **Continuous Delivery:** after CI passes, the code is automatically packaged and kept ready to release. A person still approves the release to production.
- **Continuous Deployment:** the same, but with no manual approval. Every change that passes all tests goes to production automatically.

This project is CI: every push runs the tests and builds the image.

### 5. Pipeline, stage, job, runner
- **Pipeline:** the whole automated workflow, started by an event such as a push. In GitHub Actions it is a workflow defined in a YAML file under `.github/workflows/`.
- **Stage:** a phase of the pipeline, such as test, then build, then deploy. Later stages do not run if an earlier one fails. GitHub Actions has no stage keyword; chaining jobs with `needs:` gives the same effect.
- **Job:** a group of steps that run together on one machine. This project has a `test` job and a `build` job.
- **Runner:** the machine that executes the jobs. This project uses GitHub's hosted `ubuntu-latest` runner. A self-hosted runner is also possible.

A push triggers a pipeline, which contains jobs (arranged in stages), which are executed by runners.

### 6. Where do pipeline secrets belong?
Secrets (passwords, API keys, tokens, registry credentials) must never be in the code, the Dockerfile, the workflow file or the repository, because anyone with access, including the git history, could read them. They belong in the CI platform's encrypted secrets store. In GitHub that is Settings, then Secrets and variables, then Actions. The workflow reads them with `${{ secrets.NAME }}`. Good practice: use the least privilege needed, use separate secrets per environment, rotate them regularly, revoke any that leak, and keep local `.env` files out of git with `.gitignore`. This project needs no secrets.
