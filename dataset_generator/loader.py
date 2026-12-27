"""Small reference loader for the static release. The only trainer input is the returned dict."""
from pathlib import Path
import json
from io import BytesIO
from PIL import Image
import pyarrow.parquet as pq


def records(root, split="train", subset=None):
    """Stream local Parquet. Decode images and arguments without feeding scoring metadata."""
    root=Path(root)
    tools={x["function"]["name"]:x for x in json.loads((root/"kipilot/tools.json").read_bytes())}
    paths=sorted((root/"data").glob(f"{subset or '*'}/{split}-*.parquet"))
    if not paths:
        raise ValueError("No matching split and subset")
    for path in paths:
        for batch in pq.ParquetFile(path).iter_batches(batch_size=32):
            for row in batch.to_pylist():
                messages=row["messages"]
                for msg in messages:
                    if not msg["tool_calls"]:
                        del msg["tool_calls"]
                    else:
                        for call in msg["tool_calls"]:
                            fn=call["function"]
                            fn["arguments"]=json.loads(fn["arguments"])
                    if msg["tool_call_id"] is None:
                        del msg["tool_call_id"]
                yield dict(messages=messages, tools=[tools[name] for name in row["tool_names"]],
                           images=[Image.open(BytesIO(im["bytes"])).convert("RGB") for im in row["images"]])
