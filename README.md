# Local Chatbot

A text-only chatbot built with Streamlit and LangChain. It sends prompts to a
local model served by Docker Model Runner; it does not use a hosted AI API.

## Requirements

- Linux, macOS, or Windows
- Docker Engine with Docker Model Runner, or Docker Desktop with Model Runner enabled
- Python 3.10 or newer

## Install Docker

On Ubuntu, install Docker Engine from Docker's official APT repository. Follow
the current [Docker Engine for Ubuntu instructions](https://docs.docker.com/engine/install/ubuntu/).
After adding Docker's APT repository, install and start Docker:

```bash
sudo apt update
sudo apt install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
sudo systemctl enable --now docker
sudo docker run hello-world
```

For another operating system or Linux distribution, use the relevant guide on
[Docker's installation page](https://docs.docker.com/engine/install/).

## Install Docker Model Runner

On Ubuntu or Debian with Docker Engine, install the Model Runner plugin:

```bash
sudo apt-get update
sudo apt-get install docker-model-plugin
docker model version
```

On Docker Desktop, open **Settings → AI** and enable **Docker Model Runner**.
The app connects to its local OpenAI-compatible endpoint at
`http://localhost:12434/engines/llama.cpp/v1`.

More details are in Docker's [Model Runner getting started guide](https://docs.docker.com/ai/model-runner/get-started/).

## Download and run the model

The app is configured to use `ai/qwen3:0.6B-Q4_K_M`. Pull it once while
connected to the internet:

```bash
docker model pull ai/qwen3:0.6B-Q4_K_M
```

You can test the model interactively:

```bash
docker model run ai/qwen3:0.6B-Q4_K_M
```

Exit the interactive chat with `Ctrl+C`. Docker Model Runner serves the model
locally; the app will send it prompts when you chat.

## Choose a different model

The model ID is set in `app.py` in the `ChatOpenAI` configuration:

```python
model="ai/qwen3:0.6B-Q4_K_M",
```

To switch models:

1. Choose a model and variant from the [Docker model catalog](https://hub.docker.com/u/ai).
   Check its size and hardware requirements; larger models and higher-precision
   variants generally need more memory.
2. Pull the exact model ID you want (replace the example ID with the catalog ID):

   ```bash
   docker model pull ai/qwen3:0.6B-Q4_K_M
   ```

3. Replace the `model` value in `app.py` with that exact ID.
4. Restart Streamlit. The model must also be available to Docker Model Runner.

See which models are already pulled with:

```bash
docker model list
```

### For a faster response

- Keep a small model such as the configured `0.6B` model, and choose a
  lower-size quantized variant (for example, `Q4`) when one is available.
- Ask for shorter answers; generating fewer tokens usually reduces response
  time.
- If running on CPU, Docker Model Runner's `--threads` runtime option can be
  configured for your machine. See Docker's
  [runtime and performance configuration](https://docs.docker.com/ai/model-runner/configuration/).

### For a more capable model on a high-end machine

Choose a model with more parameters, or a higher-precision variant, from the
catalog and follow the switch steps above. These can improve answer quality,
but typically need more RAM/VRAM and may respond more slowly. Start with a
moderate size and increase it only if the model fits in your available memory.
Check the model's requirements and Docker Model Runner's
[configuration options](https://docs.docker.com/ai/model-runner/configuration/)
before pulling it.

## Install and run the application

From the project directory, create and activate a virtual environment, then
install the Python dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Start the Streamlit app:

```bash
streamlit run app.py
```

Open the local URL printed by Streamlit (usually
`http://localhost:8501`) in your browser.

## Internet access and privacy

The model inference and chatbot UI run locally. Internet access is needed
initially to install Docker and Python packages and pull the model. Once these
are installed and cached, normal chatting does not send prompts to a hosted AI
service. For a fully disconnected setup, prepare the packages and model before
disconnecting. Docker Engine's Model Runner documentation notes that it may
make model-name HEAD requests to Docker Hub.
