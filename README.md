# Tiny Distributed Key–Value Store (Client-Side Replication)

This is a **very small distributed key–value storage system** for a lab:
- 2–3 independent storage nodes
- each node stores data **in-memory** (per process)
- a client replicates writes by sending them to **all nodes**
- reads can succeed even if one node is down

## Project structure
- `node.py` — storage node (FastAPI)
- `client.py` — client (replicate PUT to all nodes, GET from any node)
- `run_nodes.sh` — helper to start 3 nodes on ports 5001–5003
- `requirements.txt`

## Setup
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run nodes (3 nodes)
Terminal 1:
```bash
uvicorn node:app --port 5001
```
Terminal 2:
```bash
uvicorn node:app --port 5002
```
Terminal 3:
```bash
uvicorn node:app --port 5003
```

Or (Linux/macOS):
```bash
./run_nodes.sh
```

## Use the client

Write a value (replicated to all nodes):
```bash
python client.py put name '"Damir"'
python client.py put age 20
python client.py put profile '{"city":"Almaty","club":"Enactus"}'
```

Read a value (from any available node):
```bash
python client.py get name
```

## Failure demo
1) Start all nodes and do a write:
```bash
python client.py put test '"hello"'
```
2) Stop one node (Ctrl+C in its terminal)
3) Read still works from remaining node(s):
```bash
python client.py get test
```

## Notes
- This is **client-side replication** (simple and matches the lab).
- If a node is down during write, it misses that update (no catch-up logic).
