"""Run inside the training environment. No model weights, gradients or uploads."""
import sys, json, base64
from pathlib import Path
from boards.training.data import encode
from transformers import AutoProcessor
import torch


def main():
    torch.set_num_threads(2)
    processor=AutoProcessor.from_pretrained(str(Path("data_not_in_git/kicad-processor").resolve()),local_files_only=True)
    print("READY",flush=True)
    for line in sys.stdin:
        tools,rows=json.loads(line)
        lengths=[]
        for row in rows:
            for msg in row["messages"]:
                msg.setdefault("tool_calls",None)
            row["images"]=[dict(bytes=base64.b64decode(x)) for x in row["images"]]
            data,_=encode(processor,tools,row)
            lengths.append(len(data["input_ids"][0]))
        print(json.dumps(lengths),flush=True)


if __name__=="__main__":
    main()
