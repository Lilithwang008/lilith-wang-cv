#!/usr/bin/env python3
"""
ComfyUI 标准工作流出图脚本
用法: python comfyui_gen.py <正向提示词> <负向提示词> <输出文件名前缀>
"""
import json, sys, time, uuid, urllib.request, urllib.error, ssl

WORKFLOW_FILE = "comfyui_standard_workflow.json"
SERVER_URL = "http://127.0.0.1:8188"
MAX_WAIT = 600

def http_request(url, data=None, method="GET", timeout=30):
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    req = urllib.request.Request(url, method=method)
    req.add_header("Content-Type", "application/json")
    if data is not None:
        req.data = json.dumps(data).encode("utf-8")
    with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
        body = resp.read().decode("utf-8")
        return json.loads(body) if body else {}

def main():
    if len(sys.argv) < 4:
        print("用法: python comfyui_gen.py <正向提示词> <负向提示词> <输出文件名前缀>")
        sys.exit(1)

    pos_prompt = sys.argv[1]
    neg_prompt = sys.argv[2]
    prefix = sys.argv[3]

    # 加载工作流
    with open(WORKFLOW_FILE, "r", encoding="utf-8") as f:
        workflow = json.load(f)

    # 注入提示词
    workflow["2"]["inputs"]["text"] = pos_prompt
    workflow["3"]["inputs"]["text"] = neg_prompt
    workflow["7"]["inputs"]["filename_prefix"] = prefix

    # 提交
    client_id = str(uuid.uuid4())
    payload = {"prompt": workflow, "client_id": client_id}
    result = http_request(f"{SERVER_URL}/prompt", data=payload, method="POST")
    prompt_id = result.get("prompt_id")
    if not prompt_id:
        print(f"提交失败: {result}")
        sys.exit(1)
    print(f"已提交, Prompt ID: {prompt_id}")

    # 轮询结果
    start = time.time()
    while True:
        elapsed = time.time() - start
        if elapsed > MAX_WAIT:
            print("超时")
            sys.exit(1)
        try:
            history = http_request(f"{SERVER_URL}/history/{prompt_id}", timeout=10)
        except:
            time.sleep(3)
            continue
        if prompt_id in history:
            entry = history[prompt_id]
            status = entry.get("status", {})
            if status.get("completed") is True:
                # 获取输出图片
                outputs = entry.get("outputs", {})
                for nid, node_out in outputs.items():
                    images = node_out.get("images", [])
                    for img in images:
                        print(f"生成完成: {img['filename']}")
                break
            elif status.get("status_str") == "error":
                print(f"生成失败: {entry}")
                sys.exit(1)
        print(f"\r生成中... {int(elapsed)}s", end="")
        time.sleep(3)

if __name__ == "__main__":
    main()