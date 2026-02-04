set -euo pipefail



uvicorn node:app --port 5001 --log-level warning &
uvicorn node:app --port 5002 --log-level warning &
uvicorn node:app --port 5003 --log-level warning &

echo "Nodes running on:"
echo "  http://127.0.0.1:5001"
echo "  http://127.0.0.1:5002"
echo "  http://127.0.0.1:5003"
echo
echo "Try:"
echo "  python client.py put name '"Damir"'"
echo "  python client.py get name"
echo
echo "To stop:"
echo "  kill $(jobs -p)"
wait
